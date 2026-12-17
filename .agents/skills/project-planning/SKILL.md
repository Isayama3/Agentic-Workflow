---
name: project-planning
description: >-
  Greenfield project planning and architecture skill. Use when starting a new
  project, defining a PRD or MVP scope, designing system architecture and
  database schema, breaking work into vertical-slice milestones, or
  bootstrapping docs/ROADMAP.md, docs/ARCHITECTURE.md, and
  docs/agents/PROJECT_MAP.md before implementation begins.
---

# Project Planning & Architecture Workflow

Use this skill when starting a new project or major initiative from scratch. It produces an approval-ready blueprint and bootstraps the workspace documentation so subsequent implementation runs cleanly through `.agents/skills/feature-workflow/SKILL.md`.

## Rules
- **No application code during planning:** Only produce plans and `docs/` artifacts until the user explicitly approves the architecture and Milestone 1.
- **Ask before assuming:** If core product, stack, auth, or deployment choices are ambiguous, ask concise, high-impact questions first (group them into one short batch).
- **Vertical slices over horizontal layers:** Every milestone should deliver an end-to-end testable slice rather than isolated layers that cannot be verified until the end.
- **Keep docs lean and navigable:** Never dump giant monolithic specs into `CLAUDE.md`. Put details in `docs/` and index them in `docs/agents/PROJECT_MAP.md`.

---

## Phase 1: Discovery & Scope Alignment

Clarify and lock down:
1. **Problem & Target Users:** Who uses the product, what core job does it solve, and what language/locale (e.g. Arabic RTL, English LTR, bilingual) is required?
2. **MVP vs. Later:** Explicit **In Scope (v1)** vs. **Out of Scope (Phase 2+)** list to prevent scope creep.
3. **Stack & Repo Layout:** Backend, web, mobile, admin panel, database, queue/cache, hosting target, and folder layout (monorepo vs. multi-repo).
4. **Non-Negotiables & Guardrails:** Auth/roles, privacy/compliance, money handling (integer minor units), offline/realtime needs, or third-party integrations.

Present a brief summary and resolve any open questions before moving to Phase 2.

---

## Phase 2: Architecture & Data Model

Design and present:
1. **Folder & Module Structure:** Exact top-level folders and domain boundaries (e.g., modular monolith domains, frontend feature folders).
2. **Database Schema (ERD / Tables):** Core tables, primary/foreign keys, critical columns, constraints, indexes, and soft-delete/audit strategy.
3. **API & Contract Surface:** Key endpoints/resources, auth mechanism, pagination/error conventions, and versioning/backward-compatibility rules.
4. **UI / UX Direction:** Main user flows/screens, design system tokens to establish in `docs/DESIGN_RULES.md`, and responsive/RTL requirements.
5. **Key Risks & Trade-offs:** Top 3–5 technical or product risks and how the architecture mitigates them.

---

## Phase 3: Milestone Roadmap

Break v1 into **5–8 small, sequential milestones** (e.g., M0 Foundation & Auth → M1 Core Domain CRUD → M2 Primary User Flow → ... → M_N Polish & Launch Readiness).

For each milestone, define:
- **Goal:** One-sentence user-visible outcome.
- **Scope:** Exact folders/modules touched.
- **Verification:** Concrete targeted tests + visual/E2E check that proves the milestone is done.
- **Dependencies:** External services, env vars, or decisions needed before starting.

**APPROVAL GATE:** Present the Architecture + Milestone Roadmap to the user and wait for explicit approval before bootstrapping docs or coding.

---

## Phase 4: Workspace Docs Bootstrap (After Approval)

Once the user approves the plan, create/update the core project documentation:
1. **`CLAUDE.md`** (root): Fill in `## Project Overview & Stack` and any project-specific non-negotiable rules (keep concise).
2. **`docs/PRODUCT_BRIEF.md`**: Problem, users, v1 in-scope, and explicit out-of-scope list.
3. **`docs/ARCHITECTURE.md`**: Stack, folder layout, DB schema, auth/roles, and key decisions (ADRs).
4. **`docs/ROADMAP.md`**: Ordered milestones (`### Milestone 0: ...`, `### Milestone 1: ...`) with status markers (`[ ]`, `[~]`, `[x]`) so `feature-planner` can grep `^### ` on demand.
5. **`docs/CURRENT_STATE.md`**: Active milestone, pending decisions, and open blockers.
6. **`docs/agents/PROJECT_MAP.md`**: Concise map of folders, modules, routes, and docs so agents always read the map first instead of scanning the whole repo.
7. **`docs/DESIGN_RULES.md`**: Fill in the project's concrete color/typography/spacing tokens once brand direction is chosen.

---

## Phase 5: Handoff to Feature Execution

Once docs are bootstrapped:
- Propose starting **Milestone 0 / Milestone 1** using `.agents/skills/feature-workflow/SKILL.md` (Phase 1 Plan + Approval Gate → Phase 2 `feat/<slug>` Branch + Scoped Build → Phase 3 Targeted Tests + Code/UI Review → Phase 4 Docs Sync → Phase 5 Report + Lessons + Checkpoint Commit).
