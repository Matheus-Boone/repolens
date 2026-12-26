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
    PR["RoadmapDB Parser<br/>Project → @mod → @sub → Phase → Task (@tl)"]
    V1["Orbital & Flow Views"]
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
                └── Task (- [ ] / - [x] with @tl, @status, @prio, @area, @agent, @due, @blocker)
                     └── Sub-tasks (- [x] / - [ ] auto-calculate progress %)
```

> **Monorepos & Workspaces (multiple modules in one file):** combine `@mod:` and `@sub:` on the same task to organize multiple top-level modules inside a single `ROADMAP.md` or `ROADMAP-KANBAN.md` (e.g. `@mod:RenderEngine` `@sub:nvdec`, `@mod:API` `@sub:recording`).

---

## Visual Tour (Dual Dashboard & Synchronized Views)

### 0. Dual Dashboard (`Orbital` + `Flow`), Big Bang Motion & AI Logical Timeline (`@tl:`)
- **Orbital Radial Constellation:** physics-driven **Big Bang** radial expansion from the project core on first load, **`Replay`** button, and Timeline steps, paired with smooth cubic ease-out **camera zoom** (`animateViewTo`) and subtle **Ambient Living System** motion loops (automatically paused on inactive tabs, toggleable in `Graph` settings, and compliant with `prefers-reduced-motion`).
- **Solar System Scene:** the project is the sun, modules are planets lit by it, and submodules are moons in even rings, over a parallax starfield. Modules spread over elliptical orbits (smaller ones near the sun). Circle size follows task count, names sit inside the circles, and modules with more than 15 submodules collapse finished ones into a clickable `+N` node.
- **Horizontal Flow Tree (`[Orbital | Flow]`):** centered 3-column cinematic stage (**Modules | Submodules | Phases | Status**, defaulting to **Modules** at Project level) featuring a 4-layer **Orb** with an 80-ray radial waveform, spotlight active cards with a dual-beam & 3-layer radiant flare, and a deep **Semi-Circular Arc** fan-out with dual-ring nodes, 3-dot status meters, and smooth pagination.
- **Apple Dock Magnification (Wave Hover):** GPU-only Gaussian proximity wave across the Flow Arc & cards, KPI Dock, Toolbar, Vertical Timeline Ruler, Sidebar, `#selection` drawer (including the 15 gradient bars), Immediate Attention, Recent Changes, Kanban, and Table (respects `prefers-reduced-motion`).
- **AI Logical Timeline (`@tl:`):** vertical milestone ruler anchored to the left edge (`2×` default speed, `1×`/`2×`/`4×`, Play/Pause, scrubber) driven by logical `@tl:01`, `@tl:02`, `@tl:1.1` IDs (with deterministic `tl-auto-01` fallback) — completely decoupled from pre-RepoLens Git commit history.
- **Floating KPI Dock + Immediate Attention (`Atenção Imediata`) & `#selection` Drawer:** live `tabular-nums` KPI dock with an expandable blocker/critical alert panel, plus a hairline glass right drawer featuring a **gradient bar micro-chart (up to 15 bars)**, `2×2` KPI grid, and quick **View in Flow / Kanban** actions.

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
- **Multi-Project Library, Themes & Offline PWA:** connect multiple repositories from one local installation with **Dark / Light / Catppuccin Mocha** themes and **Theme Studio** custom themes.

---

## Official AI-Agnostic Skills (`skills/repolens/` & `skills/repolens-global/`)

RepoLens ships with two official **AI-agnostic skills** ready for Antigravity, Claude Code, Codex, Cursor, Windsurf, GitHub Copilot, or any other coding agent:

- **[`skills/repolens-global/SKILL.md`](skills/repolens-global/SKILL.md) (Universal Global Agent Setup Skill):** provides the **Universal Prompt** to configure any AI agent **globally on your machine** — creating the global `repolens` skill and registering a permanent global rule that invokes it at the end of **every planning phase** and **every delivery**, keeping both RepoLens and project documentation permanently up to date.
- **[`skills/repolens/SKILL.md`](skills/repolens/SKILL.md) (Repository Operational Skill):** complete protocol for one-time project onboarding, low-token continuous maintenance, and updating existing RepoLens projects.

### How it works

1. **Global Agent Setup (one-time per machine / agent):**
   - Creates the global `repolens` skill in your agent's global skills directory (Antigravity, Claude Code, Codex, Cursor, Windsurf, Copilot, etc.) and appends a permanent global rule (without overwriting existing rules).
   - Guarantees that **every planning phase** and **every delivery** in any RepoLens repository automatically invokes the `repolens` skill to sync roadmaps (`@tl:`, `@status:`, `@agent:`) and project documentation.
2. **One-Time Project Onboarding:**
   - Inspects your actual repository layout (folders, crates, packages, engines) to map real **Modules (`@mod:`)** and **Submodules (`@sub:`)**.
   - Reads existing roadmaps and docs (`ROADMAP*.md`, `ARCHITECTURE.md`, `ADRs`, `plans/`, `deliveries/`) **without overwriting technical documentation**.
   - Cross-references `git log` to reconcile what is already `[x]` shipped vs. `doing`, `review`, `blocked`, or `backlog`.
   - Assigns logical AI Timeline IDs (`@tl:01`..`@tl:NN` or `@tl:1.1`, `@tl:1.2`) by architectural importance (*foundation → core → key modules → integrations → backlog*) so the Orbital/Flow Timeline animation works cleanly without pulling pre-RepoLens commits.
   - Standardizes frontmatter, inline tags, and `docs/roadmap.manifest.json`.
3. **Low-Token Continuous Maintenance & Local Governance (`AGENTS.md`, `CLAUDE.md`, `.agent/rules/`, etc.):**
   - On subsequent sessions, the agent never rescans the whole repo — it incrementally updates `- [x]`, `@status:`, signs deliveries with `` `@agent:<Model Name>` ``, increments `@tl:`, and syncs affected docs after every plan and delivery.

### Universal Prompt — Global Agent Setup (run once per machine / AI agent)

> Recommended for **everyone already using RepoLens or about to install RepoLens**. Paste this prompt into your AI agent to create the global `repolens` skill and enforce automatic invocation at the end of every planning phase and every delivery (full guide in [`skills/repolens-global/SKILL.md`](skills/repolens-global/SKILL.md)):

```text
Configure my AI environment GLOBALLY on this machine to always work with RepoLens (Docs-as-a-Database — https://github.com/Matheus-Boone/repolens), following these mandatory steps without deleting or overwriting any of my existing rules or skills:

1. DETECT THE AGENT'S GLOBAL ENVIRONMENT:
   - Automatically detect which AI agent/IDE you are (Antigravity/Gemini, Claude Code, OpenAI Codex, Cursor, Windsurf, GitHub Copilot, Cline/Roo Code, or similar) and locate the machine's GLOBAL skills directory and GLOBAL permanent rules file.

2. CREATE THE GLOBAL `repolens` SKILL (`<global-skills-dir>/repolens/SKILL.md`):
   - Create (or idempotently update) the global `repolens` skill containing the complete protocol to keep RepoLens and project documentation synchronized:
     - Auto-detect RepoLens repositories (`docs/ROADMAP*.md`, `ROADMAP*.md`, `docs/roadmap.manifest.json`, `tools/repolens`) and support full onboarding when requested;
     - Follow the Docs-as-a-Database standard: YAML frontmatter (`project`, `module`, `color`, preserving `kanban-plugin: board`), `- [ ]` / `- [x]` checkboxes, sub-tasks, and backticked inline tags (`@mod:`, `@sub:`, `@tl:`, `@status:`, `@prio:`, `@area:`, `@agent:<Readable Model Name>`, `@due:`, `@blocker:`, `@est:`);
     - Apply and sequentially increment the Logical AI Timeline (`@tl:`) for new tasks/submodules (architectural order during onboarding: foundation -> core -> key modules -> integrations -> backlog);
     - At the end of EVERY PLANNING PHASE: add/update planned phases, `@mod:`, `@sub:`, tasks, sub-tasks, `@prio:`, `@area:`, `@agent:`, and sequential `@tl:` in `ROADMAP*.md` and sync planning docs without destroying ADRs or history;
     - At the end of EVERY DELIVERY: check off `- [x]` on completed tasks/sub-tasks, update `@status:` / `@blocker:`, sign `@agent:<Readable Model Name>`, log newly discovered follow-ups with incremented `@tl:`, refresh `roadmap.manifest.json`/`roadmap.history.json` (`history.py . --since-roadmap`) when applicable, and update affected project docs (`README.md`, `CHANGELOG.md`, `docs/`) while preserving ADRs and history;
     - Operate incrementally after onboarding (low token cost) and never run destructive `git push --force` or `git reset --hard` on `main`/`master`.

3. REGISTER THE GLOBAL PERMANENT RULE (AUTO-INVOCATION):
   - Append (without overwriting existing rules) a `## Global Governance — RepoLens & Documentation` section to the agent's global rules file requiring invocation of the global `repolens` skill:
     1. When starting any significant task (`@status:doing` + `@agent:<Your Model>`);
     2. At the end of EVERY planning phase (architecture, spec, sprint, or technical plan);
     3. At the end of EVERY delivery (feature, bugfix, refactor, release, or PR).
   - Enforce as Global Definition of Done (DoD) that no plan and no delivery is complete until RepoLens (`ROADMAP*.md`) and the corresponding project documentation reflect the real state of the repository.

4. FINAL VERIFICATION:
   - Confirm that both the global skill file and global rules file were written cleanly without removing prior configurations, and report the exact paths created/updated.
```

### 1-Click Onboarding / Installation Prompt (any new or existing project)

```text
Install and onboard RepoLens in this repository following skills/repolens/SKILL.md:
1. If RepoLens is not installed yet, add it as a Git submodule at tools/repolens (git submodule add https://github.com/Matheus-Boone/repolens.git tools/repolens) or use the existing standalone RepoLens installation;
2. Inspect the real codebase structure (folders, workspaces, crates, packages, services) to map genuine Main Modules (@mod:) and Submodules (@sub:);
3. Reconcile any existing roadmaps with project docs and recent git log without modifying ARCHITECTURE.md, ADRs, or specs (create docs/ROADMAP.md if none exists);
4. Standardize YAML frontmatter, inline tags (@mod:, @sub:, @status:, @prio:, @area:, @agent:), and assign logical AI Timeline IDs (@tl:01, @tl:02, ... or @tl:1.1, @tl:1.2) ordered by architectural flow (foundation -> core -> key modules -> integrations -> backlog) without relying on pre-RepoLens git history;
5. Create docs/roadmap.manifest.json and optionally generate roadmap.history.json via `python tools/repolens/history.py . --since-roadmap`;
6. Install the RepoLens continuous governance block (including @status:, @agent:, and @tl: increment rules) in this repository's agent instruction files (AGENTS.md, CLAUDE.md, .agent/rules/GEMINI.md, .cursor/rules/, or .github/copilot-instructions.md; create AGENTS.md if none exists).
```

### 1-Click Update Prompt (projects that already use RepoLens)

```text
Update RepoLens to v1.4.1 in this repository following skills/repolens/SKILL.md (mandatory steps):
1. Update the RepoLens viewer (`git submodule update --remote tools/repolens`, or pull/copy the latest `repolens.html` if installed standalone);
2. Review all existing `ROADMAP*.md` files (or create `docs/ROADMAP.md` if none exists), reconciling them with the real repository state while preserving 100% of existing tasks, subtasks, and notes, and verifying YAML frontmatter + inline tags (`@mod:`, `@sub:`, `@status:`, `@prio:`, `@area:`, `@agent:`);
3. Create and apply the new AI Logical Timeline standard (`@tl:`) across EVERY module, submodule, and task — assigning logical fictional IDs (`@tl:01`, `@tl:02`, ... or hierarchical `@tl:1.1`, `@tl:1.2`) ordered by architectural importance (foundation -> core -> key modules -> integrations -> backlog), completely decoupled from pre-RepoLens git history so no node is left without `@tl:`;
4. Update the continuous governance block (`## Governança do Roadmap (RepoLens)` / RepoLens governance) in `AGENTS.md`, `CLAUDE.md`, `.agent/rules/GEMINI.md`, `.cursor/rules/`, or `.github/copilot-instructions.md` (creating `AGENTS.md` if none exists), explicitly requiring all future agents to follow and increment `@tl:` when creating new tasks or submodules;
5. Optionally refresh `roadmap.history.json` with `python tools/repolens/history.py . --since-roadmap` to align the technical history with the new standard.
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

- [x] **1.1 Initial setup & Docker** `@sub:Infra & Core` `@prio:high` `@area:infra` `@agent:Gemini 4 Neon` `@tl:01`
- [ ] **1.2 RBAC Authentication** `@sub:Security` `@status:doing` `@prio:critical` `@area:backend` `@agent:Claude Opus 4.5` `@tl:02` `@due:2026-12-22`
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
| `@tl:` | `` `@tl:01` `` · `` `@tl:1.2` `` | Logical AI Timeline order for Orbital & Flow animations (natural sort, automatic fallback `tl-auto-01` when omitted) |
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
