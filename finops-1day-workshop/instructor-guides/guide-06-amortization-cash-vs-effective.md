# Instructor Guide — Lab 06: Amortization: Cash vs. EffectiveCost

## 1. Session Card
- **Workshop Slot**: `11:45 – 12:15` (**30 minutes** total: `4m` setup · `18m` hands-on · `8m` live debrief — *Tough Topic 2A*)
- **Lab File**: [lab-06-amortization-cash-vs-effective.html](../labs/lab-06-amortization-cash-vs-effective.html)
- **KodeKloud FOCP Alignment**: Section 6 (*Rate Optimization & Accounting — Amortization Fundamentals*)
- **Core Mental Model**: *Cash `BilledCost` records WHEN Finance pays an invoice; amortized `EffectiveCost` spreads upfront purchases evenly over every covered hour so engineers can track true unit economics.*

---

## 2. Why Students Get Stuck Here
1. **"Buying an RI Saved Money Tomorrow, Why Did January Spike 9x?"**: Without seeing cash (`$13,500`) transform directly into amortized (`$2,500/mo`) on the same `$30,000` annual total, teams misread upfront Savings Plan purchases as usage explosions.
2. **All-Upfront vs. Partial vs. No-Upfront Confusion**: Students conflate payment cash-flow schedules with engineering run-rate efficiency, instead of recognizing that amortization flattens all three onto the exact same monthly consumption curve.
3. **Double-Counting `Purchase` + Dropping `Unused` in FOCUS SQL**: Even experienced data engineers accidentally `SUM(BilledCost)` + `EffectiveCost`, or filter `CommitmentDiscountStatus = 'Used'`, hiding `Unused` fees.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — Slice the January Upfront Spike)**:
  - *Demo*: Click **1) Buy $12,000 Upfront SP** first (`$13,500` crimson tower in Jan, `$1,500` Feb–Dec), then click **2) Amortize to EffectiveCost** (all 12 bars level out at `$2,500/mo`, annual total `$30,000` untouched).
  - *Observation Check Key*: **A** (*January drops from a `$13,500` cash spike into `12` equal `$2,500` amortized towers (`$30,000` total unchanged)*).
- **Step 2 (Predict — The January Invoice Shock)**:
  - *Key*: **B** (*Usage never changed—January `BilledCost` held the `$12,000` upfront cash payment while Feb shows `$1,500` base only*).
- **Step 3 (Guided Visual Task — Payment Terms Comparison)**:
  - *Demo*: Cycle **All-Upfront (`$12k` Jan)** → **Partial 50/50 (`$6k` Jan + `$500/mo`)** → **No-Upfront (`$1k/mo`)** and point directly at the dashed emerald line holding flat at `$2,500/mo`.
  - *Observation Check Key*: **A** (*Monthly `EffectiveCost` remains flat at `$2,500/mo` across All-Upfront, Partial-Upfront, and No-Upfront*).
- **Step 4 (Interactive Ledger Hunt — Spot the Two FOCUS Traps)**:
  - *Key*: Click **`r1` (`Purchase`, `NULL`, `$12,000`)** and **`r3` (`Usage`, `Unused`, `$166.67`)**.
- **Step 5 (Hardening Challenge — Clickable FOCUS SQL Query Tokens)**:
  - *Exact 3 Tokens*:
    1. `SUM(EffectiveCost)`
    2. `ChargeCategory != 'Tax'`
    3. `Include 'Used', 'Unused', & NULL`
  - *Verified Output*: **`$4,200.00`** monthly amortized spend (`6.67% ESR`).
- **Step 6 (Transfer Check — CFO Renewal Spike)**:
  - *Key*: **B** (*Present `EffectiveCost` alongside `BilledCost`: cash spiked from SP renewal while daily run-rate stayed flat*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **Before Step 1**: *"Quick chat poll before lunch: If Procurement buys a `$12,000` 1-year All-Upfront Savings Plan on Jan 1, did the company's cloud spend actually go up by `$12,000` on Jan 1—yes or no?"*
- **At Step 4**: *"Why is hiding `Unused` commitment rows (`$166.67`) dangerous for a FinOps team? Because Engineering thinks commitment utilization is `100%` when `16.7%` of cash is silently burning unused!"*

---

## 5. FOCP Exam Tie-In
- Amortization is one of the highest-weight topics on FOCP: know **Cash (`BilledCost`) vs. Amortized (`EffectiveCost`)**, **ChargeCategory (`Purchase` vs. `Usage` vs. `Tax`)**, and **`Used` + `Unused` commitment accounting** (set up directly before Lab 07: *Fully Loaded & Blended Rates*).
