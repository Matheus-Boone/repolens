<div align="center">

# RepoLens

### The visual lens over any Git repository — *Docs-as-a-Database* Roadmap, Kanban & Analytics in a single HTML file.

[English](README.md) · [Português (BR)](README.pt-BR.md)

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-6366f1?style=for-the-badge)](https://matheus-boone.github.io/repolens/)
[![Single HTML File](https://img.shields.io/badge/Stack-Single%20HTML%20File-10b981?style=for-the-badge)](#quick-start-in-3-steps)
[![AI & Language Agnostic](https://img.shields.io/badge/Agnostic-AI%20%26%20Language-f59e0b?style=for-the-badge)](#100-ai-and-language-agnostic)
[![License: MIT](https://img.shields.io/badge/License-MIT-71717a?style=for-the-badge)](LICENSE)

<br />

![RepoLens — Orbital View](assets/screenshots/01-orbital.png)

</div>

---

## Why RepoLens?

In the era of **AI coding agents**, writing code is no longer the bottleneck — the real bottleneck is **maintaining live visibility over what is shipped, what is blocked, and which agent is working on what**.

External boards (Jira, Trello, Asana, Notion) create a **second database disconnected from Git**: your agents push commits all day while the external board drifts out of date.

**RepoLens** flips the model with a **Docs-as-a-Database** architecture:

- **Single source of truth in Git:** your `ROADMAP*.md` files live and evolve right next to your code.
- **Zero backend, zero build, zero `node_modules`:** the entire application ships as a **single self-contained HTML file (`repolens.html`)**.
- **Bidirectional read & write on disk:** in Chrome/Edge (via the *File System Access API*), connect your `docs/` folder — dragging cards in Kanban or creating new tasks (`C`) writes straight back to your `.md` file, with automatic 3-second sync.

---

## 100% AI and Language Agnostic

RepoLens does not lock you into any programming language, framework, or AI vendor:

- **Works with any stack or repo layout:** Rust (workspaces/crates), Ruby on Rails, Python, Node.js, TypeScript, Go, PHP, Java, C#, monorepos, or microservices.
- **Works with any AI agent:** Antigravity (Gemini), Claude Code (Opus/Sonnet), OpenAI Codex / GPT, Cursor, Windsurf, GitHub Copilot — any agent that can read and edit Markdown works natively with RepoLens.
- **Obsidian Kanban compatible:** automatically parses `- [ ]` / `- [x]` checklists, standard board columns (`Inbox`, `Backlog`, `Em Andamento` / `In Progress`, `Review`, `Done`), and existing `#hashtags` without breaking the Obsidian plugin.

---

## Architecture & Data Model (*Docs-as-a-Database*)

The diagram below illustrates how RepoLens bridges your Git repository, any AI agent, and 5 synchronized views with zero external database:

```mermaid
flowchart LR
  subgraph GIT["Git Repository (Single Source of Truth)"]
    MD["docs/ROADMAP*.md<br/>(Frontmatter + Checkboxes + Tags)"]
    SK["skills/repolens/SKILL.md<br/>(Official AI-Agnostic Skill)"]
  end

  subgraph AI["Any AI Coding Agent"]
    AG["Gemini / Claude / Codex / Cursor<br/>Reads context, ships code<br/>and updates @agent: & @status:"]
  end

  subgraph LENS["repolens.html (Single HTML File — Zero Backend)"]
    PR["RoadmapDB Parser<br/>Project → @mod → @sub → Phase → Task"]
    V1["Orbital View"]
    V2["Charts & Analytics"]
    V3["Bidirectional Kanban"]
    V4["Pending Table"]
    V5["Phases Roadmap"]
  end

  SK -. guides .-> AG
  AG <-- "reads & updates .md" --> MD
  MD <-- "3s auto-sync + direct write" --> PR
  PR --> V1 & V2 & V3 & V4 & V5
```

### Supported Hierarchy

```text
Project (frontmatter: project)
 └── Main Module (frontmatter: module  OR  inline: @mod:API)
      └── Submodule (inline: @sub:auth  OR  #hashtag)
           └── Phase (heading ## Phase 1 — Foundation)
                └── Task (- [ ] / - [x] with @status, @prio, @area, @agent, @due, @blocker)
                     └── Sub-tasks (- [x] / - [ ] auto-calculate progress %)
```

> **Monorepos & Workspaces (multiple modules in one file):** combine `@mod:` and `@sub:` on the same task to organize multiple top-level modules inside a single `ROADMAP.md` or `ROADMAP-KANBAN.md` (e.g. `@mod:RenderEngine` `@sub:nvdec`, `@mod:API` `@sub:recording`).

---

## Visual Tour (5 Synchronized Views)

### 1. Overview & Analytics
Fixed sidebar with a collapsible **Modules & Submodules** tree, continuous metric strip, stacked progress per phase, and proportional status distribution.

![RepoLens — Overview](assets/screenshots/02-overview.png)

### 2. AI Agent / Model Traceability (`@agent:`)
Toggle the breakdown chart across **Submodules | Agents | Areas** to instantly see completed vs. pending deliveries per AI model (`Gemini 4 Neon`, `Claude Opus 4.5`, `Claude Sonnet 4.5`, `GPT-5`) alongside per-module health.

![RepoLens — AI Agents Chart](assets/screenshots/03-agents.png)

### 3. Bidirectional Kanban with Top Scrollbar & Quick Create
6 status columns with a **top-aligned horizontal scrollbar**, drag-and-drop that writes directly to `.md`, color-coded AI model family badges, sub-task progress bars, and an inline **`+ Add`** button per column (or keyboard shortcut `C`).

![RepoLens — Interactive Kanban](assets/screenshots/04-kanban.png)

### 4. Pending Table, Phases Roadmap & Multi-Project PWA
- **Pending Table:** 1-click **`Pending Only`** toggle, sortable columns, and **CSV / JSON** export.
- **Phases Roadmap:** executive phase-by-phase breakdown with objectives, completion criteria, and progress bars.
- **Multi-Project Library & Offline PWA:** connect multiple repositories from one local installation with **Dark / Light Mode** support.

---

## Official AI-Agnostic Skill (`skills/repolens/SKILL.md`)

RepoLens ships with an official skill at [`skills/repolens/SKILL.md`](skills/repolens/SKILL.md) designed for Antigravity, Claude Code, Codex, Cursor, Windsurf, or any other agent.

### How the Skill works

1. **One-Time Project Onboarding:**
   - Inspects your actual repository layout (folders, crates, packages, engines) to map real **Modules (`@mod:`)** and **Submodules (`@sub:`)**.
   - Reads existing roadmaps and docs (`ROADMAP*.md`, `ARCHITECTURE.md`, `ADRs`, `plans/`, `deliveries/`) **without overwriting technical documentation**.
   - Cross-references `git log` to reconcile what is already `[x]` shipped vs. `doing`, `review`, `blocked`, or `backlog`.
   - Standardizes frontmatter, inline tags, and `docs/roadmap.manifest.json`.
2. **Low-Token Continuous Maintenance:**
   - On subsequent sessions, the agent never rescans the whole repo — it incrementally updates `- [x]`, `@status:`, and signs deliveries with `` `@agent:<Model Name>` ``.
3. **Automatic Governance Contract Across All Agents (`AGENTS.md`, `CLAUDE.md`, `.agent/rules/`, etc.):**
   - During onboarding, the skill injects a concise ~8-line governance block into your repo's agent instruction files (creating `AGENTS.md` if none exists). Even when RepoLens is installed **once on your machine as a multi-project PWA**, **any AI agent that opens that repository later** keeps the roadmap automatically up to date before closing a task.

### 1-Click Onboarding Prompt (copy & paste into any AI agent)

```text
Read skills/repolens/SKILL.md from RepoLens and run the initial onboarding for this repository:
1. Map real modules (@mod:) and submodules (@sub:) from the codebase structure;
2. Reconcile existing roadmaps with project docs and git log (without modifying ARCHITECTURE.md, ADRs, or specs);
3. Standardize frontmatter, inline tags (@mod:, @sub:, @status:, @prio:, @area:, @agent:), and docs/roadmap.manifest.json;
4. Install the RepoLens continuous governance contract in this repository's agent instruction files (AGENTS.md, CLAUDE.md, .agent/rules/GEMINI.md, .cursor/rules/, or .github/copilot-instructions.md).
```

---

## Quick Start in 3 Steps

### 1. Add RepoLens to your machine or repository
```bash
# Recommended: Git Submodule (update later with: git submodule update --remote tools/repolens)
git submodule add https://github.com/Matheus-Boone/repolens.git tools/repolens

# Or direct clone (also works as a standalone multi-project folder on your disk)
git clone https://github.com/Matheus-Boone/repolens.git tools/repolens
```

### 2. Structure your `docs/ROADMAP.md`
```markdown
---
project: My Project
module: Core App
color: "#6366f1"
---

## Phase 1 — Foundation
**Objective:** Ship the core architecture and authentication to production.

- [x] **1.1 Initial setup & Docker** `@sub:Infra & Core` `@prio:high` `@area:infra` `@agent:Gemini 4 Neon`
- [ ] **1.2 RBAC Authentication** `@sub:Security` `@status:doing` `@prio:critical` `@area:backend` `@agent:Claude Opus 4.5` `@due:2026-12-22`
  > Login, secure sessions, and granular role-based permissions.
  - [x] Login screen & credential validation
  - [ ] Route authorization middleware
```

### 3. Open in your browser

- **Local Folder Mode (zero server — Chrome/Edge, with direct write-back to `.md`):**
  1. Open `repolens.html` directly in your browser.
  2. Click **Connect `docs/` folder** and select your project's `docs/` directory.
- **Local HTTP Server (any browser):**
  1. Create `docs/roadmap.manifest.json`:
     ```json
     { "files": ["./ROADMAP.md"] }
     ```
  2. Run `python serve.py` (or `python -m http.server 8765`) and open `repolens.html?manifest=../../docs/roadmap.manifest.json`.

---

## Inline Tags Reference

| Tag | Example | Purpose |
| :--- | :--- | :--- |
| `@mod:` | `` `@mod:API` `` | Overrides main module (enables multiple modules inside one `.md` file) |
| `@sub:` | `` `@sub:Security` `` | Submodule / crate / domain inside the main module |
| `@status:` | `` `@status:doing` `` | `backlog` · `todo` · `doing` · `review` · `blocked` · `done` |
| `@prio:` | `` `@prio:critical` `` | `critical` (`critica`) · `high` (`alta`) · `medium` (`media`) · `low` (`baixa`) |
| `@area:` | `` `@area:backend` `` | Technical discipline (`backend`, `frontend`, `infra`, `ai`, `data`, `ux`, etc.) |
| `@agent:` | `` `@agent:Gemini 4 Neon` `` | AI model or owner (color-coded by model family, powers the Agents chart) |
| `@due:` | `` `@due:2026-12-22` `` | Due date in `YYYY-MM-DD` format |
| `@blocker:` | `` `@blocker:Waiting on DNS` `` | Highlights blocker in red and surfaces the task in **Immediate Attention** |

Full specification in [`ROADMAP_SPEC.md`](ROADMAP_SPEC.md).

---

## Keyboard Shortcuts

| Key | Action |
| :---: | :--- |
| `C` | Open **New Task** modal |
| `/` | Focus global search |
| `Esc` | Close modals |

---

## Live Demo & License

- **Try it live in your browser:** https://matheus-boone.github.io/repolens/
- **Motion Infographic (16:9):** https://matheus-boone.github.io/repolens/assets/repolens-motion.html
- **License:** [MIT](LICENSE) © [Matheus Boone](https://github.com/Matheus-Boone)
