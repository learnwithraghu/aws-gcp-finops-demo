# Pedagogy Patterns: Visual, Guided, Definite Tasks

Target learners are **Cloud and DevOps Engineers** comfortable with Terraform/HCL,
Kubernetes YAML, JSON/FOCUS billing schemas, SQL/BigQuery, and P50/P95/P99
telemetry. Lessons must build **storage strength** via active manipulation,
careful visual observation, and desirable difficulty—never passive reading.

---

## Mandatory Rule: Definite Task + Visual Observation on Every Step

Every step (`1..N`) must open with a crisp **Task Banner** showing:
- **Exact Ask**: One concrete, checkable action.
- **Live Status Pill**: Transitions from `Task pending` to `Completed ✓` only when the learner completes the ask (never blocking free `Next`/`Prev` navigation).

---

## The 4-Beat Active Loop

### Beat 1: Guided Visual Task — Act → Observe → Answer (Steps 1 & 3)
- **Goal**: Ensure learners actually *read* the isometric diagram rather than blindly clicking buttons to rush through.
- **Required 3-Phase Micro-Loop**:
  1. **Act**: Perform a specific visual manipulation on the stage (e.g., buy an upfront SP then amortize it; compare Even vs. Proportional splits; inspect 3 anomaly signatures).
  2. **Observe**: Watch the 2.5D isometric towers, beacons, and KPI readouts transform live.
  3. **Answer (4-Option Visual Observation Check)**: Once the required actions are performed, reveal a **4-option multiple-choice question** whose answer comes strictly from observing the rendered visuals (pillar heights, dollar deltas, alert beacons, peak crossings).
- **Completion Rule**: Step 1 / Step 3 flips to `Completed ✓` only after **both** the required visual actions AND selecting the correct observation option. Keep prose under 110 words.

### Beat 2: Predict-Before-Reveal (Steps 2 & 4)
- **Goal**: Force active retrieval and surface misconceptions *before* revealing the visual answer.
- **Mechanic**: Present the initial setup on the Visual Stage with the outcome masked (`?`), ask the learner to commit to 1 of 4 matched-length options, then illuminate/animate the full isometric comparison alongside diagnostic feedback. (Step 4 may alternatively use an interactive visual ledger/forensics puzzle with verification.)

### Beat 3: Hardening Challenge (Step 5)
- **Goal**: Test transfer under realistic cloud/FinOps traps ("not too easy").
- **Direct Manipulation**: Present authentic SQL, HCL, YAML, or architecture blocks with **clickable inline code tokens** or tactile pill controls—never plain `<select>` forms.
- **3-Tier Opt-In Hint Ladder** (collapsed by default):
  1. **Hint 1 (Conceptual Nudge)** — Names the governing principle without giving away the token/line.
  2. **Hint 2 (Diagnostic Clue)** — Points to the exact row, spike, or clause causing failure.
  3. **Hint 3 (Walkthrough)** — Gives the exact fix so a stuck learner is never stranded.

### Beat 4: Transfer Check & Printable Takeaway Card (Step 6)
- **Transfer Check**: One realistic production/executive scenario applying the mental model.
- **Takeaway Card**: `@media print`-ready summary card + **Print takeaway card** and **Restart lab** actions.

---

## Distractor & Feedback Hygiene

- **Equal-length options**: Every 4-option observation, prediction, and transfer question must match option word/character length (within ~15%) and grammatical structure. Never make the correct choice longer or uniquely hedged.
- **Diagnostic feedback**: Every wrong option states what the student misread on the visual or which real-world misconception leads to that choice.
