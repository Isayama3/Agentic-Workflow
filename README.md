# Agentic-Workflow

A tool-agnostic AI-first multi-agent workspace starter for building software with **Antigravity**, **OpenAI Codex**, **Claude Code**, and **Cursor** from a **single source of truth**.

It bundles:
- **Universal rules** (`CLAUDE.md` symlinked to `AGENTS.md` and `GEMINI.md`) + UI design discipline (`docs/DESIGN_RULES.md`)
- **2 orchestrator workflows** (`project-planning` for greenfield setup + `feature-workflow` for every milestone)
- **4 specialized read-only subagents** (`feature-planner`, `code-reviewer`, `docs-checker`, `ui-reviewer`)
- **17 curated skills** spanning Planning, Laravel/Backend, React/Frontend, Mobile UI, and Testing
- **Hard `PreToolUse` safety hooks** (`safety-guard.py`) that block destructive DB/Git commands, `.env` leaks, and unscoped full test suites
- **Self-improving memory** (`.agents/LESSONS.md`) fed back into every future planning phase

---

## Visual Architecture

Open [`docs/multi-agent-workflow.drawio`](./docs/multi-agent-workflow.drawio) in [diagrams.net](https://app.diagrams.net) or the VS Code Draw.io extension for the full architecture diagram.

```mermaid
flowchart TD
    Brief(["New Project Idea / Feature Milestone"]) --> Rules["Always-On Rules\nCLAUDE.md ⇄ AGENTS.md ⇄ GEMINI.md"]
    Brief --> Skills["Orchestrator Skills\nproject-planning · feature-workflow"]
    Rules --> P1["Phase 1: Discovery & Planning\nfeature-planner.md (read-only)"]
    Skills --> P1
    P1 --> Gate(["APPROVAL GATE · User OK"])
    Gate --> P2["Phase 2: Scoped Build\nfeat/* branch · Logic + UI Tokens"]
    P2 --> P3["Phase 3: Verify & Review\nTargeted Tests · code-reviewer · Visual Audit"]
    P3 -->|PASS| P4["Phase 4: Docs Sync\ndocs-checker.md · PROJECT_MAP · ROADMAP"]
    P3 -->|FAIL| Fix["Fix & Re-verify"]
    Fix -.-> P2
    P4 -->|PASS| P5["Phase 5: Report + LESSONS.md\nCheckpoint Commit Proposal"]
    P5 -.->|LESSONS.md Loop| P1
    P5 --> Rel["Scoped Diff → Optional Full Suite → Gated Commit/Push"]
```

---

## Quick Start (New Project)

1. **Clone or use this repo as a template** for your new project.
2. **Kick off with `project-planning`:** Tell your agent your product idea and ask it to plan the project using `.agents/skills/project-planning/SKILL.md`.
   - It will align on MVP scope, design the architecture & DB schema, propose 5–8 vertical-slice milestones, wait for your approval, and bootstrap `CLAUDE.md`, `docs/PRODUCT_BRIEF.md`, `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, `docs/CURRENT_STATE.md`, and `docs/agents/PROJECT_MAP.md`.
3. **Build milestone by milestone with `feature-workflow`:** Every non-trivial feature runs through the 5-phase pipeline below.

---

## The 5-Phase Feature Workflow

Defined in [`.agents/skills/feature-workflow/SKILL.md`](./.agents/skills/feature-workflow/SKILL.md):

| Phase | Owner | What Happens |
| :--- | :--- | :--- |
| **1. Discovery & Planning** | `feature-planner` (read-only) | Reads `CLAUDE.md`, `.agents/LESSONS.md`, `docs/agents/PROJECT_MAP.md`, and `docs/ROADMAP.md`, then returns a concise plan. **Stops at the Approval Gate** until you approve. |
| **2. Scoped Build** | Builder | Creates a `feat/<slug>` branch (when on `main`/`master`) and implements strictly within the approved scope, following backward-compatibility and `docs/DESIGN_RULES.md`. |
| **3. Verify & Review** | Builder + `code-reviewer` + `ui-reviewer` | Runs **targeted tests & static analysis only** (never a full suite unless asked), performs desktop (`1440px`) + mobile (`390px`) visual self-audit for UI work, and spawns an independent `code-reviewer` (`P0–P3`). Loops back on `FAIL`. |
| **4. Docs Sync** | Builder + `docs-checker` | Updates `docs/agents/PROJECT_MAP.md` and `docs/ROADMAP.md`, then verifies `PASS` with `docs-checker`. |
| **5. Report & Lessons** | Builder | Logs reusable gotchas to `.agents/LESSONS.md`, reports exit codes/logs/verdicts, and proposes a checkpoint commit on the feature branch (never commits/pushes without approval). |

---

## Subagents

All subagents live in `.agents/agents/` and are symlinked to `.claude/agents/` and `.codex/agents/`:

| Subagent | Role | Mode |
| :--- | :--- | :--- |
| [`feature-planner.md`](./.agents/agents/feature-planner.md) | Reads maps, rules, and lessons to produce an approval-ready plan | Read-only |
| [`code-reviewer.md`](./.agents/agents/code-reviewer.md) | Independent diff audit for security, DB/API safety, architecture, and tests (`PASS`/`FAIL`) | Read-only |
| [`docs-checker.md`](./.agents/agents/docs-checker.md) | Verifies `docs/agents/` and `docs/ROADMAP.md` match structural/flow changes (`PASS`/`FAIL`) | Read-only |
| [`ui-reviewer.md`](./.agents/agents/ui-reviewer.md) | Reviews desktop/mobile & light/dark screenshots against `docs/DESIGN_RULES.md` (`P0–P3`) | Read-only |

---

## Hard Safety Hooks (`PreToolUse`)

Enforced automatically via [`.agents/scripts/safety-guard.py`](./.agents/scripts/safety-guard.py) (wired into [`.agents/hooks.json`](./.agents/hooks.json) for Antigravity and [`.claude/settings.json`](./.claude/settings.json) for Claude Code):

| Action | Rule | Blocked / Gated Commands |
| :--- | :--- | :--- |
| `DENY` | **DB Safety** | `migrate:fresh`, `migrate:reset`, `db:wipe`, `DROP DATABASE/SCHEMA/TABLE` |
| `DENY` | **Git Hygiene** | `git reset`, `git clean`, `git stash`, `git restore`, `git checkout -- / .` |
| `DENY` | **Secrets (`.env`)** | Reading or printing `.env*` files via shell commands |
| `DENY` | **Full Test Suite** | Unscoped `php artisan test` or `flutter test` without a target file or `--filter`/`--name` |
| `ASK` | **Release Gate** | `git commit` and `git push` require explicit user approval |

---

## Installed Skills (17 Total)

All skills live in `.agents/skills/` and are symlinked into `.claude/skills/`, `.codex/skills/`, and `.cursor/skills/`:

- **Planning & Workflow (2):** `project-planning`, `feature-workflow`
- **Backend / Laravel (9):** `laravel-best-practices`, `filament-development`, `octane-development`, `scramble-development`, `telescope-debugging`, `deploying-to-cloud`, `infer-conventions`, `tailwindcss-development`, `testing-best-practices`
- **Frontend & UI Craft (4):** `vercel-react-best-practices`, `frontend-design`, `emil-design-eng`, `make-interfaces-feel-better`
- **Mobile & QA (2):** `mobile-app-ui-design`, `webapp-testing`

---

## Directory Structure & Multi-Tool Sync

```text
.
├── CLAUDE.md                        # Canonical workspace rules (edit here)
├── AGENTS.md -> CLAUDE.md           # Symlink for Antigravity & Codex
├── GEMINI.md -> CLAUDE.md           # Symlink for Antigravity & Gemini CLI
├── README.md                        # This guide
├── skills-lock.json                 # External skill version lockfile
├── docs/
│   ├── DESIGN_RULES.md              # UI/UX, RTL, accessibility & visual self-audit rules
│   └── multi-agent-workflow.drawio  # Full workflow diagram (diagrams.net)
├── .agents/                         # Canonical source of truth (Antigravity + shared)
│   ├── agents/                      # 4 read-only subagent definitions
│   ├── scripts/safety-guard.py      # PreToolUse safety hook script
│   ├── skills/                      # 17 skills (each with SKILL.md)
│   ├── hooks.json                   # Antigravity PreToolUse hook config
│   └── LESSONS.md                   # Recurring gotchas & rules learned
├── .claude/                         # Claude Code config + symlinks -> ../.agents/*
│   ├── agents/                      # Symlinks to ../../.agents/agents/*
│   ├── skills/                      # Symlinks to ../../.agents/skills/*
│   └── settings.json                # Claude Code PreToolUse hook config
├── .codex/                          # OpenAI Codex symlinks -> ../.agents/*
│   ├── agents/                      # Symlinks to ../../.agents/agents/*
│   └── skills/                      # Symlinks to ../../.agents/skills/*
└── .cursor/                         # Cursor symlinks -> ../.agents/*
    └── skills/                      # Symlinks to ../../.agents/skills/*
```

> **Tip:** Always edit rules in `CLAUDE.md` and skills/agents in `.agents/` — every symlinked tool picks up changes automatically.
