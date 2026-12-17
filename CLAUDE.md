# Project Rules (`CLAUDE.md`)

> Fill in the **Project Overview & Stack** section below once the new project's stack and folder structure are decided.

## Project Overview & Stack
- **Folders / Repos:** <!-- e.g., backend/, web/, mobile/, docs/ -->
- **Stack:** <!-- e.g., Next.js / Laravel / Flutter / FastAPI -->
- Work only in the folders your task names. Other workstreams may be editing other folders; never overwrite their uncommitted work.

## Non-negotiable rules
- **Security and privacy:** never print, copy or commit secrets or `.env` files. Never log tokens, credentials, or sensitive personal data.
- **Database and migrations:** never run tests, migrations, seeders or tinker on a development or production database. Use `_test` databases only. No destructive migration on an existing database without the owner's separate approval.
- **API compatibility:** keep existing endpoints and fields backward compatible; coordinate any breaking contract change with all affected clients.
- **Dependencies:** ask before adding or removing any dependency.
- **Git and release:** never commit, push, deploy or release unless the user asks. Never use `git checkout/restore/stash/reset/clean` on uncommitted work.

## UI Design & Self-Verification (`docs/DESIGN_RULES.md`)
- All UI work follows `docs/DESIGN_RULES.md` alongside any repo-specific design spec.
- **Before coding:** Inspect adjacent sections on the target page to ensure visual distinction and adherence to `docs/DESIGN_RULES.md`.
- **After coding (Self-Visual Audit):** When a browser/Playwright tool is available and the local dev server is running, open the affected route on `localhost`, capture **desktop (1440px)** and **mobile (390px)** screenshots, and critically inspect hierarchy, alignment/RTL, contrast, whitespace, and section variety.
- **Iterate before reporting:** If anything looks flat, repetitive, or misaligned, fix it and re-capture until polished—only then report completion.

## Working rules
- **Mandatory Feature Workflow:** For every new feature, milestone, or non-trivial change, follow `.agents/skills/feature-workflow/SKILL.md` (Phase 1 Plan + Approval Gate → Phase 2 Branching Gate `feat/<slug>` + Scoped Build → Phase 3 Targeted Tests + Code Review + Asset & Visual Audit → Phase 4 Docs Sync → Phase 5 Report + Lessons + Checkpoint Commit proposal on feature branch).
- One milestone per session: read this file and the relevant `docs/ROADMAP.md` section (if present), plan, wait for approval, implement, then append a short note to `docs/ROADMAP.md`.
- Read files by name and only the parts you need.

## Testing
- Run only the tests covering your change; never a full suite unless the user asks. Routine tests, builds and renders run directly in Bash with output redirected to a log file. Report the exit code, counts, failures and the log path.

## Subagents
- Models and limits follow `~/.claude/CLAUDE.md`. Visual reviews go to `.agents/agents/ui-reviewer.md`. Pass the testing rule above to any subagent. Nested subagents only when genuinely needed.

## Documentation (read on demand; never auto-import large documents here)
- Agent maps: `docs/agents/PROJECT_MAP.md` (create once project structure is set). Read the map first, then only the files it points to. Any change that adds, removes, renames or moves a module, screen, route, table, flag, permission or documented flow MUST update `docs/agents/` in the same change.
- Lessons learned: `.agents/LESSONS.md`.
