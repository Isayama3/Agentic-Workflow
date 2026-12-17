# Lessons Learned & Recurring Gotchas

Read-before-plan and update-after-feature log shared across all AI coding tools (Antigravity, Claude Code, Codex, etc.).

## Rules for Adding an Entry
- **Only record reusable lessons:** gotchas, subtle bugs, failed review findings, or user corrections that could happen again. Never log routine task summaries.
- **Keep each entry <= 2 lines:** `- [YYYY-MM-DD] **Gotcha:** <what went wrong or surprised us> -> **Rule:** <how to avoid it next time>.`
- **Promote repeated lessons:** if the same mistake happens twice, promote it into `.agents/agents/code-reviewer.md` or `.agents/scripts/safety-guard.py`.

---

## General (Workspace-Wide)
- [2026-12-16] **Gotcha:** Running `npm run build` while `next dev` is running in the same worktree corrupts `.next` cache. -> **Rule:** Stop `next dev` before `npm run build`, or build in a separate worktree.
- [2026-12-16] **Gotcha:** Working on two features in the same repo folder causes mixed diffs and file collisions. -> **Rule:** Use `git worktree` (one branch + folder per parallel feature in the same repo).

## Project-Specific
<!-- Add repo/module-specific gotchas here as you build -->
