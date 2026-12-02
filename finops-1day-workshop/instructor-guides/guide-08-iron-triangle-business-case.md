# Instructor Guide — Lab 08: Iron Triangle & FinOps Business Case

## 1. Session Card
- **Workshop Slot**: `13:40 – 14:05` (**25 minutes** total: `3m` setup · `16m` hands-on · `6m` live debrief)
- **Lab File**: [lab-08-iron-triangle-business-case.html](../labs/lab-08-iron-triangle-business-case.html)
- **KodeKloud FOCP Alignment**: Section 6 (*Iron Triangle + 3-Step FinOps Business Case*)
- **Core Mental Model**: *Every cloud decision balances Speed, Quality, and Cost; win executive buy-in with a 3-step Business Case (Impact vs. Effort/Risk → Payback & ROI) instead of chasing low-ROI busywork.*

---

## 2. Why Students Get Stuck Here
1. **Confusing Cloud Savings with Zero-Cost Wins**: Engineers often propose multi-week refactors saving `$400/mo` without pricing `$4,000/wk` engineering payroll—turning a "cost save" into a `40-month` negative-ROI project.
2. **Ignoring Opportunity Cost**: Focusing purely on `$6k/mo` database tuning while stalling a `$150k/mo` revenue launch destroys business value.
3. **Treating FinOps as Absolute Cost-Cutting**: Good FinOps intentionally lets teams choose **Speed + Quality** during launches and optimize cost right afterward.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — Iron Triangle Simulator)**:
  - *Demo*: Click **Speed + Quality (`$48k/mo`)**, **Speed + Low Cost (`99.1% SLA Breach Risk`)**, and **Quality + Low Cost (`6-Wk Refactor Delay`)** to watch the third isometric bar spike or drop.
  - *Observation Check Key*: **A** (*Optimizing any two Iron Triangle vertices always pushes pressure onto the third—Cost, Quality, or Speed*).
- **Step 2 (Predict — Negative-ROI Refactor Trap)**:
  - *Key*: **B** (*Defer it—`$16,000` engineering cost for `$400/mo` savings needs `40 months` to pay back (`-70%` Yr-1 ROI)*).
- **Step 3 (Guided Visual Task — 3-Step Business Case Canvas)**:
  - *Demo*: Step through **1) Financial Impact (`$96k/yr`)**, **2) Labor Effort (`$12k / 3 wks`)**, and **3) Payback & Approve (`1.5 mo · 700% ROI`)**.
  - *Observation Check Key*: **A** (*Quantifying `$96k/yr` Impact vs `$12k` Effort proves a `1.5-month` payback and `700%` Year-1 ROI*).
- **Step 4 (Predict — Opportunity Cost)**:
  - *Key*: **B** (*Ship the `$150k/mo` Q4 launch first (`$1.8M/yr` upside vs `$72k/yr` save), then schedule cleanup next sprint*).
- **Step 5 (Hardening Challenge — Sprint Backlog Prioritizer)**:
  - *Exact Safe Solution*: Select **A (`0.5w / $4,200`) + B (`2.5w / $6,500`) + C (`1.5w / $3,800`)** = **`4.5 eng-wks` (`$18,000` labor)**, **`$14,500/mo` saved** (`1.2 mo` payback, `0` Q4 freeze breaches).
  - *Avoid*: **D** (`5.0w` for `$500/mo` = negative ROI trap) and **E** (`Q4 Freeze Breach`).
- **Step 6 (Transfer Check — Product Owner Value Mindset)**:
  - *Key*: **B** (*Rank engineering effort against business value: skip low-ROI busywork and never trade away Q4 uptime*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **At Step 2**: *"Think back to your last quarter's backlog—who remembers an engineering optimization ticket that burned weeks of sprint time to save lunch money on S3?"*
- **At Step 5**: *"Notice how Item E looks huge (`$9,000/mo`), yet selecting it fails the challenge immediately. Why? Because violating a Q4 revenue freeze breaks the Iron Triangle."*

---

## 5. FOCP Exam Tie-In
- FOCP **Decision Making & Business Value** questions anchor on the **Iron Triangle** (Speed / Quality / Cost tradeoffs), **Business Value Drives Decisions**, and justifying FinOps work using **Payback Period / ROI / Opportunity Cost**.
