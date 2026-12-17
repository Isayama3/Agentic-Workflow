# Design Rules (`DESIGN_RULES.md`)

Concrete UI/UX taste, layout discipline, and accessibility standards across this workspace. Supplement this file with project-specific theme tokens once the brand identity is defined.

---

## 1. Brand Identity & Tokens
- **Intentional, clean aesthetic:** Define and use semantic theme tokens (surfaces, borders, radii, typography, primary accent).
- **Zero "AI slop":** Never use heavy/multicolor gradients, neon glow effects, arbitrary box shadows, or generic SaaS templates unless explicitly part of the design system.
- **No raw hex, arbitrary px font sizes, or arbitrary radii** in components—always use the named theme tokens.

## 2. Visual Distinction Between Adjacent Sections
- **Never repeat the same card silhouette in two consecutive sections.**
- **Differentiate static info from interactive controls:**
  - Static trust/info items must not look like clickable buttons/pills.
  - Interactive cards and links should carry clear affordances (directional chevron, hover border/surface shift, cursor pointer).

## 3. Card Containment — No Floating Text Under Images
- **Contain image + label pairs cleanly inside structured cards** rather than leaving floating captions directly on the page background, unless explicitly designed as an editorial hero/banner with an intentional overlay.
- **Image sizing safety:** Every fill-mode image (`next/image` with `fill` or equivalent) must live inside a `relative` parent with explicit `w-full`, `overflow-hidden`, and an `aspect-*` or explicit height class so it can never escape its container.

## 4. Signal Over Noise — No Empty-Feeling Metadata
- **Do not display low or sparse counts** on discovery cards where they draw attention to small catalog volume.
- **Avoid redundant labels:** Do not stack unnecessary pills on photos or repeat section-level branding inside every card when it adds no new information.
- **Aligned baselines:** Equal-height cards in grids must align titles, prices, and CTAs on shared horizontal baselines (`h-full flex flex-col`, `min-h-[2lh]` / `line-clamp-2`, `mt-auto`).

## 5. Directional & RTL Discipline (when supporting Arabic/RTL)
- **Logical properties everywhere:** Always use `text-start`, `ps-*`, `pe-*`, `ms-*`, `me-*`, `start-*`, `end-*` (or `EdgeInsetsDirectional`/`AlignmentDirectional` in Flutter)—never physical `left`/`right` except for intentional LTR isolates (phone numbers, codes, SKUs).
- **Directional icons:** Chevrons and arrows must point in the reading direction and nudge in the reading direction on hover.
- **Consistent numerals:** Never mix Western (`0-9`) and Eastern Arabic (`٠-٩`) numerals in the same card or view; use `tabular-nums` on prices, totals, counts, and pagination.

## 6. Accessibility Baseline (WCAG AA)
- **Contrast ≥ 4.5:1** for all body text, badges, strikethrough prices, and form error messages.
- **Light swatches/surfaces:** Always apply a crisp border so white/cream/pastel elements never vanish against light backgrounds.
- **Touch targets:** Minimum `44px` (`min-h-11`) on web interactive elements and `48dp` on mobile.
- **Keyboard & screen-reader semantics:**
  - Visible focus rings (`focus-visible:ring-2`)—never remove focus outlines without a visible replacement.
  - Semantic lists (`<ul>`/`<li>`), `aria-label` on icon-only buttons, `aria-hidden="true"` on decorative SVGs, `aria-busy` on async submit buttons, `aria-describedby` + `aria-invalid` on form errors, and `prefers-reduced-motion`.
  - Fixed bottom bars and drawers must respect `env(safe-area-inset-bottom)` / SafeArea.

---

## 7. Mandatory UI Self-Verification Workflow

Every agent performing UI work must follow this 3-step loop before reporting completion:

1. **Pre-code inspection:** Read `docs/DESIGN_RULES.md` (and any repo-specific design spec) and inspect adjacent sections on the target page to guarantee visual distinction and token consistency.
2. **Post-code visual self-audit:**
   - Run `typecheck` and `lint` (and `build` only when `next dev` is not running in the same worktree).
   - If a browser or Playwright tool is available and `localhost` is reachable, open every affected route and capture **desktop (`1440px`)** and **mobile (`390px`)** screenshots.
   - Critically inspect the screenshots for hierarchy, baseline alignment, RTL/LTR flow, contrast, awkward whitespace, or repetitive/default layouts.
3. **Iterate before reporting:** If anything looks flat, misaligned, or repetitive, fix it and re-capture until polished—only then report completion to the user.
