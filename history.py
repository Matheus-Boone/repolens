#!/usr/bin/env python3
"""Deterministic Git history extractor for RepoLens (zero LLM tokens).

Reads Git commit metadata and historical versions of ROADMAP*.md files to build
`roadmap.history.json` with:
  - `events`: lean execution milestones (roadmap diffs + code commit milestones)
  - `snapshots`: chronological progress snapshots per module/submodule (for Timelapse)

Usage:
    python history.py [repo_path] [--out PATH] [--max-commits 250] [--no-code-commits] [--since-roadmap]
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

ROADMAP_RE = re.compile(r"^roadmap.*\.md$", re.IGNORECASE)
SPEC_FILE_RE = re.compile(r"[-_.]spec\.md$", re.IGNORECASE)
TAG_BT_RE = re.compile(r"`@([a-z]+):([^`]+)`", re.IGNORECASE)
TAG_PL_RE = re.compile(r'(?:^|\s)@([a-z]+):(?:"([^"]+)"|([^\s`]+))', re.IGNORECASE)
HASHTAG_RE = re.compile(r"(?:^|\s)#([a-zA-Z0-9À-ÿ_-]{2,})")
HEADING_RE = re.compile(r"^(#{2,3})\s+(.+)$")
ROOT_TASK_RE = re.compile(r"^-\s+\[([ xX])\]\s+(.+)$")
SUB_TASK_RE = re.compile(r"^\s{2,}-\s+\[([ xX])\]\s+(.+)$")
CONV_COMMIT_RE = re.compile(r"^(feat|fix|refactor|perf|build|ci|docs|test|chore|style)(?:\(([^)]+)\))?!?:\s*(.+)$", re.IGNORECASE)

IGNORED_DIRS = {
    ".git", "node_modules", "dist", "build", "target", "vendor",
    ".venv", "venv", "__pycache__", ".next", ".nuxt", "coverage",
}
STRUCTURAL_HEADINGS = (
    "pendências priorizadas", "pendencias priorizadas",
    "escopo técnico", "escopo tecnico",
    "critérios de conclusão", "criterios de conclusao",
    "notas", "observações", "observacoes", "referências", "referencias",
)


def strip_accents(text: str) -> str:
    return "".join(
        ch for ch in unicodedata.normalize("NFD", text)
        if unicodedata.category(ch) != "Mn"
    )


def slugify(text: str) -> str:
    s = strip_accents(text.lower())
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:64]


def clean_title(raw: str) -> str:
    s = TAG_BT_RE.sub("", raw)
    s = TAG_PL_RE.sub("", s)
    s = re.sub(r"(?:^|\s)#[a-zA-Z0-9À-ÿ_-]{2,}", "", s)
    s = re.sub(r"\s*·\s*\[Roadmap\]\([^)]+\)", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)
    s = re.sub(r"\*\*(.*?)\*\*", r"\1", s)
    s = re.sub(r"\*(.*?)\*", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\s+[:\-–—]\s*$", "", s)
    s = re.sub(r"\s{2,}", " ", s).strip()
    return s


def extract_tags(line: str) -> dict:
    tags = {}
    for m in TAG_BT_RE.finditer(line):
        tags[m.group(1).lower()] = m.group(2).strip()
    for m in TAG_PL_RE.finditer(line):
        k = m.group(1).lower()
        if k not in tags:
            tags[k] = (m.group(2) or m.group(3) or "").strip()
    return tags


def normalize_status(val: str):
    if not val:
        return None
    v = strip_accents(val.lower().strip())
    if v in ("backlog", "inbox"):
        return "backlog"
    if v in ("todo", "afazer", "pendente", "next"):
        return "todo"
    if v in ("doing", "wip", "andamento", "in_progress", "progresso"):
        return "doing"
    if v in ("review", "revisao", "qa", "homolog"):
        return "review"
    if v in ("blocked", "bloqueado", "impedido"):
        return "blocked"
    if v in ("done", "concluido", "fechado"):
        return "done"
    return None


def infer_status_from_heading(heading: str) -> str:
    h = strip_accents(heading.lower())
    if any(k in h for k in ("andamento", "progresso", "doing", "wip")):
        return "doing"
    if any(k in h for k in ("backlog", "inbox", "futuro", "ideias")):
        return "backlog"
    if any(k in h for k in ("bloqueado", "blocked", "impedido")):
        return "blocked"
    if any(k in h for k in ("revisao", "review", "homolog", "qa")):
        return "review"
    if any(k in h for k in ("concluido", "concluidas", "done", "entregue", "finalizado")):
        return "done"
    return "todo"


def parse_frontmatter(raw: str):
    meta = {}
    body = raw
    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n?", raw)
    if m:
        for line in m.group(1).splitlines():
            kv = re.match(r"^\s*([a-zA-Z0-9_-]+)\s*:\s*(.+?)\s*$", line)
            if kv:
                val = kv.group(2).strip().strip('"').strip("'")
                meta[kv.group(1).lower()] = val
        body = raw[m.end():]
    return meta, body


def parse_roadmap_markdown(file_name: str, raw: str) -> list:
    meta, body = parse_frontmatter(raw)
    h1_m = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    h1_title = clean_title(h1_m.group(1)) if h1_m else ""
    default_module = (
        meta.get("module")
        or re.sub(r"^Roadmap\s*[—–-]\s*", "", h1_title, flags=re.IGNORECASE)
        or Path(file_name).stem
    )
    default_sub = meta.get("submodule") or "Sem submódulo"
    default_owner = meta.get("agent") or meta.get("owner") or ""

    tasks = []
    inferred_status = "todo"
    current_task = None
    in_fence = False

    for line in body.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        hm = HEADING_RE.match(line)
        if hm:
            level = len(hm.group(1))
            raw_heading = hm.group(2).strip()
            if level == 3 and strip_accents(raw_heading.lower()).startswith(STRUCTURAL_HEADINGS):
                current_task = None
                continue
            current_task = None
            clean_h = re.sub(r"\[id:[^\]]+\]", "", raw_heading, flags=re.IGNORECASE).strip()
            inferred_status = infer_status_from_heading(clean_h)
            continue

        rm = ROOT_TASK_RE.match(line)
        if rm:
            checked = rm.group(1).lower() == "x"
            content = rm.group(2)
            tags = extract_tags(content)
            hashtags = [m.group(1) for m in HASHTAG_RE.finditer(content)]
            status = "done" if checked else (normalize_status(tags.get("status")) or inferred_status or "todo")
            module = tags.get("mod") or tags.get("module") or default_module
            submodule = tags.get("sub") or tags.get("submodule") or default_sub
            if submodule == "Sem submódulo" and hashtags:
                submodule = hashtags[0].capitalize()

            cleaned = clean_title(content)
            title = cleaned
            colon_idx = cleaned.find("): ")
            if 0 < colon_idx < 110:
                title = cleaned[: colon_idx + 1].strip()

            key = f"{slugify(module)}/{slugify(submodule)}/{slugify(title)}"
            current_task = {
                "key": key,
                "fileName": file_name,
                "module": module,
                "submodule": submodule,
                "title": title,
                "status": status,
                "checked": checked,
                "agent": tags.get("agent") or tags.get("owner") or default_owner,
                "tl": tags.get("tl") or "",
                "blocker": tags.get("blocker") or "",
                "subtasks": {},
            }
            tasks.append(current_task)
            continue

        if current_task is not None:
            sm = SUB_TASK_RE.match(line)
            if sm:
                sub_checked = sm.group(1).lower() == "x"
                sub_title = clean_title(sm.group(2))
                if sub_title:
                    current_task["subtasks"][slugify(sub_title)] = {
                        "title": sub_title,
                        "done": sub_checked,
                    }

    return tasks


def run_git(repo: Path, args: list) -> str:
    kwargs = {}
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    proc = subprocess.run(
        ["git", *args],
        cwd=str(repo),
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        **kwargs,
    )
    if proc.returncode != 0:
        return ""
    return proc.stdout


def find_repo_root(start: Path) -> Path:
    out = run_git(start, ["rev-parse", "--show-toplevel"]).strip()
    return Path(out) if out else start.resolve()


def discover_roadmaps(repo: Path) -> list:
    found = []
    for manifest_candidate in (repo / "docs" / "roadmap.manifest.json", repo / "roadmap.manifest.json"):
        if manifest_candidate.is_file():
            try:
                manifest = json.loads(manifest_candidate.read_text(encoding="utf-8"))
                for item in manifest.get("files", []):
                    raw_path = item if isinstance(item, str) else item.get("path", "")
                    if not raw_path:
                        continue
                    resolved = (manifest_candidate.parent / raw_path).resolve()
                    try:
                        rel = resolved.relative_to(repo.resolve()).as_posix()
                    except ValueError:
                        continue
                    if rel not in found and resolved.is_file():
                        found.append(rel)
            except Exception:
                pass
    if found:
        return found

    for candidate_dir in (repo / "docs", repo):
        if not candidate_dir.is_dir():
            continue
        for entry in sorted(candidate_dir.iterdir()):
            if entry.is_file() and ROADMAP_RE.match(entry.name) and not SPEC_FILE_RE.search(entry.name):
                rel = entry.relative_to(repo).as_posix()
                if rel not in found:
                    found.append(rel)
    if not found:
        tracked = run_git(repo, ["ls-files"]).splitlines()
        for rel in tracked:
            parts = Path(rel).parts
            if any(p in IGNORED_DIRS for p in parts):
                continue
            name = Path(rel).name
            if ROADMAP_RE.match(name) and not SPEC_FILE_RE.search(name):
                found.append(rel)
    return found


def build_snapshot(ts: str, commit: str, tasks_by_key: dict) -> dict:
    by_status = {}
    modules = {}
    done = 0
    total = len(tasks_by_key)

    for t in tasks_by_key.values():
        st = t["status"]
        by_status[st] = by_status.get(st, 0) + 1
        if st == "done":
            done += 1

        mod = modules.setdefault(t["module"], {"done": 0, "total": 0, "byStatus": {}, "subs": {}})
        mod["total"] += 1
        mod["byStatus"][st] = mod["byStatus"].get(st, 0) + 1
        if st == "done":
            mod["done"] += 1

        sub = mod["subs"].setdefault(t["submodule"], {"done": 0, "total": 0, "byStatus": {}})
        sub["total"] += 1
        sub["byStatus"][st] = sub["byStatus"].get(st, 0) + 1
        if st == "done":
            sub["done"] += 1

    return {
        "ts": ts,
        "commit": commit[:7],
        "done": done,
        "total": total,
        "byStatus": by_status,
        "modules": modules,
    }


def make_event_id(prefix: str, commit: str, key: str, etype: str) -> str:
    digest = hashlib.sha1(f"{commit}:{key}:{etype}".encode("utf-8")).hexdigest()[:10]
    return f"{prefix}:{commit[:7]}:{digest}"


def parse_iso_ts(ts: str):
    if not ts:
        return None
    try:
        return datetime.fromisoformat(ts.strip().replace("Z", "+00:00"))
    except ValueError:
        return None


def is_before_ts(ts: str, cutoff_ts: str) -> bool:
    if not ts or not cutoff_ts:
        return False
    dt = parse_iso_ts(ts)
    cutoff = parse_iso_ts(cutoff_ts)
    if dt is None or cutoff is None:
        return ts < cutoff_ts
    if (dt.tzinfo is None) != (cutoff.tzinfo is None):
        dt = dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
        cutoff = cutoff.replace(tzinfo=timezone.utc) if cutoff.tzinfo is None else cutoff.astimezone(timezone.utc)
    return dt < cutoff


def extract_roadmap_history(repo: Path, roadmap_rels: list):
    if not roadmap_rels:
        return [], [], set(), {}, ""

    raw_log = run_git(
        repo,
        ["log", "--reverse", "--format=%H\x1f%aI\x1f%an\x1f%s", "--", *roadmap_rels],
    )
    commits = []
    for line in raw_log.splitlines():
        parts = line.split("\x1f")
        if len(parts) == 4:
            commits.append(parts)

    events = []
    snapshots = []
    roadmap_commit_hashes = set()
    prev_tasks = {}
    is_first_snapshot = True
    first_roadmap_ts = commits[0][1] if commits else ""

    for full_hash, iso_ts, author, subject in commits:
        roadmap_commit_hashes.add(full_hash)
        curr_tasks = {}
        for rel in roadmap_rels:
            content = run_git(repo, ["show", f"{full_hash}:{rel}"])
            if not content:
                continue
            for t in parse_roadmap_markdown(Path(rel).name, content):
                curr_tasks[t["key"]] = t

        if not curr_tasks:
            continue

        short_hash = full_hash[:7]

        if is_first_snapshot:
            is_first_snapshot = False
            done_count = sum(1 for t in curr_tasks.values() if t["status"] == "done")
            events.append({
                "id": make_event_id("rm", full_hash, "bootstrap", "created"),
                "ts": iso_ts,
                "source": "roadmap",
                "type": "created",
                "module": next(iter(curr_tasks.values()))["module"],
                "submodule": "",
                "title": f"Roadmap inicializado ({len(curr_tasks)} tasks, {done_count} concluídas)",
                "agent": author,
                "commit": short_hash,
            })
        else:
            for key, task in curr_tasks.items():
                old = prev_tasks.get(key)
                agent = task["agent"] or author
                if old is None:
                    etype = "completed" if task["status"] == "done" else (
                        "started" if task["status"] == "doing" else "created"
                    )
                    events.append({
                        "id": make_event_id("rm", full_hash, key, etype),
                        "ts": iso_ts,
                        "source": "roadmap",
                        "type": etype,
                        "module": task["module"],
                        "submodule": task["submodule"],
                        "title": task["title"],
                        "agent": agent,
                        "commit": short_hash,
                    })
                else:
                    if old["status"] != task["status"]:
                        if task["status"] == "done":
                            etype = "completed"
                        elif task["status"] == "doing":
                            etype = "started"
                        elif task["status"] == "blocked":
                            etype = "blocked"
                        elif task["status"] == "review":
                            etype = "review"
                        elif old["status"] == "done":
                            etype = "reopened"
                        else:
                            etype = "status"
                        events.append({
                            "id": make_event_id("rm", full_hash, key, etype),
                            "ts": iso_ts,
                            "source": "roadmap",
                            "type": etype,
                            "from": old["status"],
                            "to": task["status"],
                            "module": task["module"],
                            "submodule": task["submodule"],
                            "title": task["title"],
                            "agent": agent,
                            "commit": short_hash,
                        })
                    else:
                        newly_done_subs = [
                            sub["title"]
                            for sk, sub in task["subtasks"].items()
                            if sub["done"] and not old["subtasks"].get(sk, {}).get("done")
                        ]
                        if newly_done_subs:
                            label = (
                                newly_done_subs[0]
                                if len(newly_done_subs) == 1
                                else f"{len(newly_done_subs)} sub-tasks concluídas em {task['title']}"
                            )
                            events.append({
                                "id": make_event_id("rm", full_hash, key, "subtask_done"),
                                "ts": iso_ts,
                                "source": "roadmap",
                                "type": "subtask_done",
                                "module": task["module"],
                                "submodule": task["submodule"],
                                "title": label,
                                "taskTitle": task["title"],
                                "agent": agent,
                                "commit": short_hash,
                            })

        snapshots.append(build_snapshot(iso_ts, full_hash, curr_tasks))
        prev_tasks = curr_tasks

    return events, snapshots, roadmap_commit_hashes, prev_tasks, first_roadmap_ts


def build_module_hints(tasks_by_key: dict) -> list:
    hints = []
    seen = set()
    for t in tasks_by_key.values():
        for label, is_sub in ((t["submodule"], True), (t["module"], False)):
            if not label or label == "Sem submódulo":
                continue
            token = slugify(label)
            if len(token) >= 3 and (token, is_sub) not in seen:
                seen.add((token, is_sub))
                hints.append((token, t["module"], t["submodule"] if is_sub else ""))
    # Prefer longer/more specific tokens first
    hints.sort(key=lambda x: len(x[0]), reverse=True)
    return hints


def infer_module_from_commit(subject: str, files: list, hints: list, fallback_module: str):
    scope = ""
    cm = CONV_COMMIT_RE.match(subject)
    if cm and cm.group(2):
        scope = cm.group(2).strip()

    haystack = slugify(scope + " " + " ".join(files[:20]))
    for token, mod, sub in hints:
        if token in haystack:
            return mod, sub

    if scope:
        return fallback_module, scope.capitalize()

    # Fallback to most frequent top-level directory
    dirs = {}
    for f in files:
        parts = Path(f).parts
        if len(parts) > 1 and parts[0] not in IGNORED_DIRS:
            dirs[parts[0]] = dirs.get(parts[0], 0) + 1
    if dirs:
        top_dir = max(dirs.items(), key=lambda kv: kv[1])[0]
        return fallback_module, top_dir

    return fallback_module, ""


def extract_code_commit_milestones(
    repo: Path,
    skip_hashes: set,
    hints: list,
    fallback_module: str,
    max_commits: int,
    first_roadmap_ts: str = "",
    since_roadmap: bool = False,
) -> list:
    raw = run_git(
        repo,
        [
            "log",
            "--no-merges",
            f"-n{max_commits}",
            "--format=\x1e%H\x1f%aI\x1f%an\x1f%s",
            "--numstat",
        ],
    )
    if not raw:
        return []

    events = []
    for block in raw.split("\x1e"):
        block = block.strip()
        if not block:
            continue
        lines = block.splitlines()
        header = lines[0].split("\x1f")
        if len(header) != 4:
            continue
        full_hash, iso_ts, author, subject = header
        if full_hash in skip_hashes:
            continue

        pre_roadmap = is_before_ts(iso_ts, first_roadmap_ts)
        if since_roadmap and pre_roadmap:
            continue

        # Skip noisy automated/style-only commits
        low_subj = subject.lower().strip()
        if low_subj.startswith(("merge ", "revert ", "wip", "style:", "format:")):
            continue

        files = []
        for stat_line in lines[1:]:
            cols = stat_line.split("\t")
            if len(cols) >= 3:
                fpath = cols[2].strip()
                if fpath and not ROADMAP_RE.match(Path(fpath).name) and Path(fpath).name != "roadmap.history.json":
                    files.append(fpath)

        if not files:
            continue

        mod, sub = infer_module_from_commit(subject, files, hints, fallback_module)
        clean_subj = subject.strip()
        cm = CONV_COMMIT_RE.match(clean_subj)
        commit_kind = cm.group(1).lower() if cm else "commit"

        events.append({
            "id": make_event_id("git", full_hash, clean_subj, "commit"),
            "ts": iso_ts,
            "source": "git",
            "type": "commit",
            "kind": commit_kind,
            "module": mod,
            "submodule": sub,
            "title": clean_subj,
            "agent": author,
            "commit": full_hash[:7],
            "filesCount": len(files),
            "preRoadmap": pre_roadmap,
        })

    return events


def normalize_remote_url(raw: str) -> str:
    url = (raw or "").strip()
    if not url:
        return ""
    m = re.match(r"^git@([^:]+):(.+?)(?:\.git)?$", url)
    if m:
        return f"https://{m.group(1)}/{m.group(2)}"
    m = re.match(r"^ssh://git@([^/]+)/(.+?)(?:\.git)?$", url)
    if m:
        return f"https://{m.group(1)}/{m.group(2)}"
    if url.startswith(("http://", "https://")):
        return re.sub(r"\.git$", "", url)
    return ""


def parse_git_refs(raw_refs: str) -> list:
    refs = []
    if not raw_refs.strip():
        return refs
    for part in raw_refs.split(","):
        item = part.strip()
        if not item:
            continue
        if "->" in item:
            left, right = [x.strip() for x in item.split("->", 1)]
            if left == "HEAD":
                refs.append({"name": right, "kind": "head"})
            else:
                refs.append({"name": right, "kind": "remote"})
        elif item.startswith("tag: "):
            refs.append({"name": item[5:].strip(), "kind": "tag"})
        elif "/" in item:
            refs.append({"name": item, "kind": "remote"})
        elif item == "HEAD":
            refs.append({"name": "HEAD", "kind": "head"})
        else:
            refs.append({"name": item, "kind": "branch"})
    return refs


def format_git_version(raw_describe: str) -> str:
    val = (raw_describe or "").strip()
    if not val:
        return ""
    # Convert git describe "v1.1.0-3-g270a6ca" -> "v1.1.0+3"
    m = re.match(r"^(.+?)-(\d+)-g[0-9a-f]+$", val)
    if m:
        return f"{m.group(1)}+{m.group(2)}"
    if re.fullmatch(r"[0-9a-f]{7,12}", val):
        return f"#{val[:7]}"
    return val


def extract_git_status(repo: Path, max_changes: int = 500, max_ignored: int = 200) -> dict:
    raw = run_git(repo, ["status", "--porcelain=v2", "--branch", "-uall", "--ignored=matching"])
    branch = ""
    upstream = ""
    ahead = 0
    behind = 0
    changes = []
    ignored = []
    summary = {
        "total": 0, "staged": 0, "modified": 0,
        "untracked": 0, "deleted": 0, "renamed": 0, "conflicted": 0, "ignored": 0,
    }

    for line in raw.splitlines():
        if line.startswith("# branch.head "):
            branch = line[len("# branch.head "):].strip()
        elif line.startswith("# branch.upstream "):
            upstream = line[len("# branch.upstream "):].strip()
        elif line.startswith("# branch.ab "):
            m = re.search(r"\+(\d+)\s+-(\d+)", line)
            if m:
                ahead = int(m.group(1))
                behind = int(m.group(2))
        elif line.startswith("! "):
            rel = line[2:].strip().replace("\\", "/")
            is_dir = rel.endswith("/")
            clean_rel = rel.rstrip("/")
            summary["ignored"] += 1
            if len(ignored) < max_ignored and clean_rel:
                p = Path(clean_rel)
                ignored.append({
                    "path": rel,
                    "dir": p.parent.as_posix() if p.parent.as_posix() != "." else "",
                    "file": p.name + ("/" if is_dir else ""),
                    "status": "I",
                    "staged": False,
                    "isDir": is_dir,
                })
        elif line.startswith("? "):
            rel = line[2:].strip().replace("\\", "/")
            summary["total"] += 1
            summary["untracked"] += 1
            if len(changes) < max_changes:
                p = Path(rel)
                changes.append({
                    "path": rel,
                    "dir": p.parent.as_posix() if p.parent.as_posix() != "." else "",
                    "file": p.name,
                    "status": "U",
                    "staged": False,
                })
        elif line.startswith(("1 ", "2 ", "u ")):
            parts = line.split(" ")
            xy = parts[1] if len(parts) > 1 else ".."
            x_code, y_code = (xy[0], xy[1]) if len(xy) >= 2 else (".", ".")
            staged = x_code not in (".", "?")
            if line.startswith("u "):
                rel = parts[-1]
                st = "C"
                summary["conflicted"] += 1
            elif line.startswith("2 "):
                # 2 XY sub mH mI mW hH hI Xscore path\torigPath
                tab_split = line.split("\t", 1)[0]
                rel = tab_split.split(" ", 9)[-1]
                st = "R"
                summary["renamed"] += 1
            else:
                rel = line.split(" ", 8)[-1]
                code = y_code if y_code != "." else x_code
                st = code if code in ("M", "A", "D", "R", "C") else "M"
                if st == "D":
                    summary["deleted"] += 1
                elif st == "A":
                    summary["staged"] += 1
                else:
                    summary["modified"] += 1
            rel = rel.strip().replace("\\", "/")
            summary["total"] += 1
            if staged and st != "A":
                summary["staged"] += 1
            if len(changes) < max_changes:
                p = Path(rel)
                changes.append({
                    "path": rel,
                    "dir": p.parent.as_posix() if p.parent.as_posix() != "." else "",
                    "file": p.name,
                    "status": st,
                    "staged": staged,
                })

    remote_raw = run_git(repo, ["remote", "get-url", "origin"]).strip()
    remote_url = normalize_remote_url(remote_raw)
    describe_raw = run_git(repo, ["describe", "--tags", "--always", "--abbrev=7"]).strip()
    version_label = format_git_version(describe_raw)

    return {
        "branch": branch or "HEAD",
        "version": version_label,
        "upstream": upstream,
        "remoteUrl": remote_url,
        "ahead": ahead,
        "behind": behind,
        "summary": summary,
        "changes": changes,
        "ignored": ignored,
    }


def extract_git_graph(
    repo: Path,
    hints: list,
    fallback_module: str,
    roadmap_counts: dict,
    max_graph: int = 80,
    first_roadmap_ts: str = "",
) -> list:
    raw = run_git(
        repo,
        [
            "log",
            "--all",
            "--topo-order",
            f"-n{max_graph}",
            "--format=\x1e%H\x1f%P\x1f%D\x1f%aI\x1f%an\x1f%s",
            "--numstat",
        ],
    )
    if not raw:
        return []

    nodes = []
    for block in raw.split("\x1e"):
        block = block.strip()
        if not block:
            continue
        lines = block.splitlines()
        header = lines[0].split("\x1f")
        if len(header) != 6:
            continue
        full_hash, parents_raw, refs_raw, iso_ts, author, subject = header
        short_hash = full_hash[:7]
        parents = [p[:7] for p in parents_raw.split() if p]
        files = []
        for stat_line in lines[1:]:
            cols = stat_line.split("\t")
            if len(cols) >= 3 and cols[2].strip():
                files.append(cols[2].strip())

        mod, sub = infer_module_from_commit(subject, files, hints, fallback_module)
        nodes.append({
            "hash": short_hash,
            "fullHash": full_hash,
            "parents": parents,
            "refs": parse_git_refs(refs_raw),
            "ts": iso_ts,
            "author": author,
            "subject": subject.strip(),
            "isMerge": len(parents) > 1,
            "filesCount": len(files),
            "module": mod,
            "submodule": sub,
            "roadmapCount": roadmap_counts.get(short_hash, 0),
            "preRoadmap": is_before_ts(iso_ts, first_roadmap_ts),
        })
    return nodes


def build_history_payload(
    target: Path,
    max_commits: int = 200,
    max_events: int = 400,
    max_graph: int = 80,
    include_code_commits: bool = True,
    since_roadmap: bool = False,
) -> tuple:
    repo = find_repo_root(target)
    if not (repo / ".git").exists():
        raise RuntimeError(f"Nenhum repositório Git encontrado em {repo}")

    roadmaps = discover_roadmaps(repo)
    rm_events, snapshots, rm_hashes, latest_tasks, first_roadmap_ts = extract_roadmap_history(repo, roadmaps)

    fallback_module = next(iter(latest_tasks.values()))["module"] if latest_tasks else repo.name
    hints = build_module_hints(latest_tasks)

    git_events = []
    if include_code_commits:
        git_events = extract_code_commit_milestones(
            repo,
            rm_hashes,
            hints,
            fallback_module,
            max_commits,
            first_roadmap_ts=first_roadmap_ts,
            since_roadmap=since_roadmap,
        )

    all_events = rm_events + git_events
    all_events.sort(key=lambda e: e.get("ts", ""), reverse=True)
    all_events = all_events[:max_events]

    rm_counts = {}
    for ev in rm_events:
        ch = ev.get("commit")
        if ch:
            rm_counts[ch] = rm_counts.get(ch, 0) + 1

    git_status = extract_git_status(repo)
    git_graph = extract_git_graph(
        repo,
        hints,
        fallback_module,
        rm_counts,
        max_graph=max_graph,
        first_roadmap_ts=first_roadmap_ts,
    )

    payload = {
        "version": 2,
        "generatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repoPath": str(repo),
        "roadmaps": roadmaps,
        "firstRoadmapTs": first_roadmap_ts,
        "events": all_events,
        "snapshots": snapshots,
        "git": {
            **git_status,
            "graph": git_graph,
        },
    }
    return repo, roadmaps, payload, len(rm_events), len(git_events)


def main():
    parser = argparse.ArgumentParser(
        description="Gera roadmap.history.json (Timeline + Git Status + Commit Graph, 0 tokens de IA)."
    )
    parser.add_argument("path", nargs="?", default=".", help="Caminho do repositório Git (padrão: diretório atual)")
    parser.add_argument("--out", default="", help="Caminho de saída do JSON (padrão: mesma pasta dos ROADMAP*.md)")
    parser.add_argument("--max-commits", type=int, default=200, help="Máximo de commits de código analisados (padrão: 200)")
    parser.add_argument("--max-events", type=int, default=400, help="Máximo de eventos salvos no JSON (padrão: 400)")
    parser.add_argument("--max-graph", type=int, default=80, help="Máximo de commits no Git Graph (padrão: 80)")
    parser.add_argument("--no-code-commits", action="store_true", help="Extrai apenas diffs de ROADMAP*.md (ignora commits de código)")
    parser.add_argument(
        "--since-roadmap",
        action="store_true",
        help="Filtra eventos de commits de código para manter apenas os posteriores ao primeiro commit de ROADMAP*.md (mantendo o Git Graph completo com preRoadmap)",
    )
    args = parser.parse_args()

    target = Path(args.path).resolve()
    if not target.exists():
        sys.stderr.write(f"Erro: caminho não encontrado: {target}\n")
        sys.exit(1)

    try:
        repo, roadmaps, payload, rm_len, git_len = build_history_payload(
            target,
            max_commits=args.max_commits,
            max_events=args.max_events,
            max_graph=args.max_graph,
            include_code_commits=not args.no_code_commits,
            since_roadmap=args.since_roadmap,
        )
    except RuntimeError as err:
        sys.stderr.write(f"Erro: {err}\n")
        sys.exit(1)

    if args.out:
        out_path = Path(args.out)
        if not out_path.is_absolute():
            out_path = (Path.cwd() / out_path).resolve()
    elif roadmaps:
        out_path = (repo / Path(roadmaps[0]).parent / "roadmap.history.json").resolve()
    else:
        out_path = (repo / "roadmap.history.json").resolve()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    git_info = payload["git"]
    print(
        f"OK: {out_path} ({len(payload['events'])} eventos: {rm_len} roadmap, "
        f"{git_len} git; {len(payload['snapshots'])} snapshots; "
        f"branch {git_info['branch']} · {git_info['summary']['total']} alterações · {len(git_info['graph'])} nós no grafo)"
    )


if __name__ == "__main__":
    main()
