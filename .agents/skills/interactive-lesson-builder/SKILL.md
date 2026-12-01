---
name: interactive-lesson-builder
description: >-
  Use when designing or authoring standalone interactive single-page HTML
  learning labs with 2.5D isometric visual stages, definite per-step tasks,
  active-recall predictions, progressive hints, and constraint-solving challenges.
---

# Interactive Lesson Builder

Build standalone, studio-grade single-page HTML learning labs inspired by Byte
Sized Algorithms: visual, isometric, tightly scoped, guided by a concrete ask
and visual observation check on every step, and hard enough to forge durable
mental models for Cloud and DevOps engineers.

## Non-Negotiable Rules

1. **100% Standalone Single-Page HTML**: Each `.html` file runs completely
   independently with ZERO Course Guide drawers, ZERO cross-lab links, and ZERO
   external runtime CDN scripts, fonts, stylesheets, or image requests. All CSS,
   JS, inline SVG icons, and 2.5D isometric visuals live inside one file that
   works offline via `file://` and embedded in any LMS.
2. **Definite Task + Visual Observation Check on Every Step**: Open-ended
   "explore sliders" steps are forbidden. Every step (`1..N`) must display a
   clear **Task Banner** (`Pending` → `Completed ✓`). Every Guided Visual Task
   step (Steps 1 & 3) MUST follow the **Act → Observe → Answer** loop: after the
   learner completes the visual action, reveal a **4-option Visual Observation
   Check** derived strictly from what changed on the isometric visual stage.
3. **Free Navigation Always**: Never lock steps, step pills, or `Prev`/`Next`
   buttons behind completing a task or passing a challenge. Track task
   completion and mastery via visual checkmarks persisted in `localStorage`.
4. **Studio Visual Choreography**: Render a blueprint dot-grid Visual Stage
   featuring 2.5D isometric SVG blocks (3-face lighting), animated cost/data
   conduits, bespoke inline SVG iconography, and **direct manipulation**
   (clickable SVG blocks, clickable ledger rows, clickable inline code tokens)
   instead of raw `<select>` dropdowns. See
   [html-engine-spec.md](./references/html-engine-spec.md).
5. **Desirable Difficulty**: Follow the **4-Beat Active Loop**
   (`Guided Visual Task` → `Predict-Before-Reveal` → `Hardening Challenge` →
   `Transfer Check & Printable Takeaway Card`) defined in
   [pedagogy-patterns.md](./references/pedagogy-patterns.md).
6. **Apply Installed Design Skills**: Consult `frontend-design`,
   `web-design-guidelines`, and `data-visualization` for palette restraint,
   accessible focus, zero-based charts, and typography.

## Authoring Workflow

1. **Scope the Standalone Unit**: Define 1 core mental model (10–15 min), its
   2.5D isometric visual metaphor, and the exact task + observation check for
   each step.
2. **Design the 6 Steps**:
   - Steps 1 & 3: **Guided Visual Tasks** (visual action → 4-option Visual Observation Check).
   - Steps 2 & 4: **Predict-Before-Reveal** gates (or interactive visual verification puzzle).
   - Step 5: **Hardening Challenge** using clickable code tokens or tactile controls + 3-tier opt-in hint ladder.
   - Step 6: **Transfer Check** + `@media print` Takeaway Card + **Restart lab**.
3. **Verify Every Gate Before Completion**:
   - [ ] Zero external `http(s)://` `<script>`, `<link>`, `@import`, or `<img>` URLs.
   - [ ] Zero cross-lab links (`index.html`, `01-`, etc.) and zero native `<select>` elements.
   - [ ] Every step `1..6` has an explicit Task Banner; Steps 1 & 3 include a 4-option Visual Observation Check triggered after visual interaction.
   - [ ] `node --check` passes cleanly on the inline `<script>`.
   - [ ] `history.replaceState` (`?step=N`), safe `←`/`→` nav, `localStorage` persistence, `prefers-reduced-motion`, and `@media print` verified.
