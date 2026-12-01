# Standalone Single-Page HTML Engine Specification

Every lesson is a **100% standalone, zero-CDN single-page HTML file** (`<!DOCTYPE html>`)
with inline `<style>`, inline `<script>`, inline SVG iconography, and a 2.5D
isometric SVG Visual Stage.

---

## 1. Zero-Dependency & Standalone Rules

- **No cross-lab coupling**: No Course Guide drawer, no `index.html` back-links, and no `Next: Lab XX` buttons. Each file is completely self-contained.
- **Zero external runtime assets**: No `<script src="https://...">`, no `<link href="https://...">`, no `@import url(...)`, and no external `<img>` icons. Everything renders offline via `file://` and inside any LMS iframe.
- **System font stacks + tabular metrics**:
  - Sans UI: `-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif`
  - Monospace (code, SQL, HCL, numbers): `ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace`
  - Always apply `font-variant-numeric: tabular-nums` and `Intl.NumberFormat('en-US', ...)` to currency, percentages, and counters.

---

## 2. Studio Blueprint Palette & Visual Stage

- **Default Dark Studio Theme** (`data-theme="dark"`):
  - Canvas `#0B1020`, Surface `#121A2D`, Elevated `#19233B`, Border `#263454`
  - Ink `#E6EDF7`, Muted `#93A7C8`
  - Accents: Cobalt `#3B82F6` / `#60A5FA`, Emerald `#10B981` / `#34D399` (savings/valid), Amber `#F59E0B` / `#FBBF24` (warning/cash spike), Crimson `#F43F5E` / `#FB7185` (waste/bug)
- **Light Blueprint Theme** (`data-theme="light"`):
  - Canvas `#F4F6FA`, Surface `#FFFFFF`, Elevated `#EAF0F7`, Border `#CBD5E1`, Ink `#0F172A`, Muted `#475569`
- **Blueprint Dot-Grid Stage**: Style the `.stage-canvas` background with a subtle `radial-gradient` 20px dot grid so the 2.5D isometric diagrams sit inside an engineered workbench.
- **2.5D Isometric SVG Conventions**:
  - Render 3D-style blocks using a clean `isoBox(cx, baseY, rx, ry, h, topFill, leftFill, rightFill, strokeCol, extraAttrs)` SVG helper with top, left, and right faces shaded distinctly plus optional SVG `<pattern>` hatching for waste/unallocated blocks.
  - Animate data/cost conduits using subtle SVG `stroke-dasharray` pulses (disabled automatically under `@media (prefers-reduced-motion: reduce)`).
  - Use crisp inline `20x20` stroke SVG icons (`aria-hidden="true"`) inside headers, KPI tiles, and task banners.

---

## 3. Direct Manipulation Controls (No Native `<select>`)

- **Never use `<select>` dropdowns** inside step controls or challenges.
- **Clickable Inline Code Tokens**: For SQL/HCL/YAML debugging steps, render styled code blocks where buggy clauses are interactive `<button type="button" class="code-token">` pills. Clicking a token focuses its inline candidate chip bar to swap values cleanly.
- **Visual Observation Block**: On Guided Visual Task steps (Steps 1 & 3), render a `.obs-box` card containing the 4-option Visual Observation Check as soon as the visual actions are complete (or previewed with a clear lock-free prompt to complete the visual actions first).
- **Clickable SVG Elements**: Isometric stacks, towers, or rows should respond directly to clicks (`role="button"`, `tabindex="0"`, `Enter`/`Space` key handlers) as well as paired accessible buttons.

---

## 4. Chrome, Navigation, Persistence & Accessibility

- **Top Bar (`56px`)**: Lesson emblem + title + phase pill | 6 clickable step pills (`1..6`, showing `✓` when step task completed) | Theme toggle + 2-click `Reset` button.
- **Split-Pane Workspace**: Desktop `>= 960px` uses `minmax(0, 1.32fr) minmax(360px, 1fr)`; mobile `< 960px` stacks Visual Stage cleanly above the Task & Narrative pane.
- **URL & Keyboard**: Sync `?step=N` with `history.replaceState`; support `ArrowLeft` / `ArrowRight` guarded against `INPUT`, `TEXTAREA`, `SELECT`, or `isContentEditable`.
- **`localStorage`**: Key `finops-lab:<lesson-id>` wrapped in `try/catch`, storing `{ lastStep, visitedSteps, completedSteps, predictions, challengePassed, hintsUsed, completedAt }`.
- **Accessibility & Print**: `aria-current="step"`, `aria-live="polite"`, `:focus-visible` outlines, explicit CSS `transition` property lists (never `transition: all`), `@media (prefers-reduced-motion: reduce)`, and `@media print` hiding chrome and printing the Step 6 Takeaway Card cleanly.
