---
name: feature-workflow
description: >-
  Multi-agent feature development workflow for this workspace. Use whenever
  building a new feature, milestone, or non-trivial change to orchestrate
  Planning, Approval Gate, Scoped Build, Targeted Verification, Independent
  Code/UI Review, and Docs Sync Verification.
---

# Feature Workflow (Multi-Agent Pipeline)

Follow this 5-phase pipeline for every new feature or milestone. Keep work strictly inside the target folder(s) named in the task. If working on multiple features in the **same** repo concurrently, isolate each feature in its own `git worktree` branch.

## Phase 1: Discovery & Planning (`feature-planner` subagent)

1. Delegate discovery to a read-only **Feature Planner** subagent following the instructions in `.agents/agents/feature-planner.md` (use `research` subagent in Antigravity, `feature-planner` in Claude Code, or a read-only agent in Codex).
2. Present the planner's concise plan to the user.
3. **APPROVAL GATE:** Wait for the user's explicit approval before creating or editing any code files. Do not skip this gate for non-trivial features.

## Phase 2: Scoped Build (Builder)

Before editing files on a new feature or multi-milestone initiative:
- **Branching Gate:** If the target repo is currently on `master`/`main` and has no unrelated uncommitted work, create a dedicated feature branch (e.g., `git checkout -b feat/<short-slug>`) so `main`/`master` stays clean and protected from accidental auto-deploy. Never run `git checkout`/`reset`/`stash`/`clean` in a way that discards uncommitted work.

Implement the approved plan strictly inside the target folder(s):
- Ask the user before adding or removing any dependency.
- Keep existing API endpoints and fields backward compatible.
- Never run migrations, tests, seeders, or tinker against dev/prod DBs (`_test` DB only). Never run `migrate:fresh`, `db:wipe`, or destructive migrations without separate approval.
- Never log tokens, secrets, or sensitive personal data.
- For UI work: inspect adjacent sections first, follow `docs/DESIGN_RULES.md` + the repo's design spec, use theme tokens only, and use logical directional properties (`start`/`end`) where applicable.

## Phase 3: Targeted Verification & Independent Review

Run verification and independent review (in parallel where possible):

1. **Targeted Tests & Static Analysis (changed files ONLY — never run a full suite unless explicitly asked):**
   - Run the targeted test, lint, and typecheck/static-analysis commands for the stack being modified (never run `npm run build` while `next dev` is running in the same worktree).
   - Redirect verbose test/build output to a log file and record exit code, counts, failures, and log path.
2. **Visual Audit & Live E2E (when UI or cross-app flows changed):**
   - **Web:** verify published assets match installed packages and confirm zero console/404 JS errors; open the affected routes on `localhost` at **Desktop (1440px)** and **Mobile (390px)**, inspect hierarchy/alignment/contrast/whitespace, and iterate until polished.
   - **Cross-App E2E (when a feature spans backend + frontend/mobile):** start a throwaway local server against an isolated `*_test` database (never dev/prod) and stop it after verification.
   - **UI Review:** send rendered screenshots to `.agents/agents/ui-reviewer.md` when visual review is requested.
3. **Independent Code Review (`code-reviewer` subagent):**
   - Spawn a separate read-only subagent using `.agents/agents/code-reviewer.md` to review the `git diff` and new files.
   - Pass the testing policy (targeted tests only, no full suite) to every subagent.
4. **PASS / FAIL Gate:**
   - If tests fail, visual audit finds issues, or `code-reviewer` returns `FAIL` (any P0/P1 finding): fix the issues and re-run Phase 3 until `PASS`.

## Phase 4: Docs Sync & Verification (`docs-checker` subagent)

A task is **not done** until docs match the code:
1. Update `docs/agents/` (starting from `PROJECT_MAP.md`) for any added, removed, renamed, or moved module, screen/page, route, state manager, table, endpoint, flag, permission, or flow.
2. Append a short milestone note to `docs/ROADMAP.md` (if present).
3. Spawn a separate read-only **`docs-checker`** subagent using `.agents/agents/docs-checker.md` to verify `PASS`. If `FAIL`, apply the missing doc updates before reporting.

## Phase 5: Completion Report, Lessons & Release Gate

1. **Capture Reusable Lessons (`.agents/LESSONS.md`):**
   - If you hit a non-obvious codebase gotcha, a `FAIL` finding from `code-reviewer` / `ui-reviewer` / tests, or a user correction during this feature, append a concise entry (<= 2 lines) under the relevant section in `.agents/LESSONS.md`. Skip if nothing reusable occurred.
2. **Report concisely to the user:**
   - Summary of changes and files touched.
   - Exact targeted tests/checks run, exit codes, log path, and an explicit note that the **full test suite was not run**.
   - Verdicts from `code-reviewer`, `docs-checker`, and visual audit (plus any lessons recorded, deviations, or tech debt).
3. **CHECKPOINT COMMIT & RELEASE GATE:**
   - **Never** run `git push`, `deploy`, merge into `master`/`main`, or any destructive git command (`reset`, `restore`, `stash`, `clean`) unless the user explicitly asks.
   - To avoid accumulating hundreds of uncommitted files across milestones: once Phase 3 and Phase 4 pass on a **feature branch** (never directly on `master`/`main`), propose a concise conventional commit message (e.g., `feat(api): add user onboarding`) and ask the user for a one-word go-ahead to create a local checkpoint commit (or commit locally if the user pre-authorized milestone checkpoint commits for the session).
