# FinOps Visual Lab — KodeKloud FOCP Placement Guide

Every HTML lab in `finops-lab/` is a **100% standalone, zero-CDN, single-page interactive lab** capped strictly at **4 topics (Steps 1–4)**:
1. **Guided Visual Task** (`Act → Observe → Answer` with a 4-option Visual Observation Check)
2. **Predict-Before-Reveal / Visual Verification**
3. **Hardening Challenge** (all interactive fix cards visible simultaneously, live isometric stage updates, itemized diagnostics, & 3-tier opt-in hints)
4. **Transfer Check & Printable Takeaway Card** (`@media print`-ready + **Restart lab**)

Designed to drop directly after matching lessons in the **KodeKloud Prep Course — FinOps Certified Practitioner (FOCP)** (`https://kodekloud.com/courses/finops-certified-practitioner`), with **zero cross-lab links or shared hub required**.

---

## Syllabus Placement Map (KodeKloud Sections 1–7)

| KodeKloud Section | Target Placement (After Lesson) | Lab File | Topics | Status | What the Interactive Lab Hardens |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **1. Introduction to FinOps** | *(No interactive lab needed)* | — | — | Skip | Short onboarding concepts (*Why FinOps*, *State of FinOps*, *Day in the Life*) work well with video + flashcards. |
| **2. FinOps Framework & 3. FinOps Personas** | *FinOps Personas Real World Scenarios* | `sec2-principles-personas.html` | 4 | **Planned** | Interactive Persona-to-Action & Principle triage across Crawl / Walk / Run maturity (~30% of FOCP exam conceptual weight). |
| **4. Cloud Cost Management** | *How to Start Managing Your AWS Cloud Cost (Demo)* | [sec4a-tagging-labels.html](./sec4a-tagging-labels.html) | 4 | **Ready** | Drain unallocated pillars, Day-0 forward-only tag activation lag, fixing 3 broken multi-line HCL tag/label blocks (`team` casing & GCP lowercase regex), & CI `default_tags` guardrails. |
| **4. Cloud Cost Management** | *How to Start Managing Your GCP Cloud Cost (Demo)* | [sec4b-shared-cost-allocation.html](./sec4b-shared-cost-allocation.html) | 4 | **Ready** | Even vs. proportional shared EKS/NAT splits, AWS tag sprawl vs. GCP project hierarchy boundaries, 3-policy Showback/Chargeback configuration (`Data <= $800`), & rollout readiness. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Inform Phase Overview* | [sec5a-anomaly-detection.html](./sec5a-anomaly-detection.html) | 4 | **Ready** | Static vs. DoD % vs. Same-Weekday baselines, `% + $` impact floor trap across Dev/Prod, zero-fatigue threshold tuning (`2/2` leaks, `0` noise), & owner-routed Slack alerts. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Operate Phase* (after *Inform Overview*) | [sec5b-anomaly-forensics.html](./sec5b-anomaly-forensics.html) | 4 | **Ready** | Hourly curve forensics (retry loops, unpartitioned BigQuery scans, idle GPUs), weekend plateau diagnosis, `<= 3`-click root-cause drill-down + `maximum_bytes_billed` fix. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Optimize Phase* (Compute Telemetry) | [sec5c-rightsizing-telemetry.html](./sec5c-rightsizing-telemetry.html) | 4 | **Ready** | P95/P99 telemetry headroom vs. 85% risk line, `02:00 UTC` 24h-average OOM trap, rightsizing a 4-workload fleet by `>= 35%` with `0` OOMs, & Graviton/ARM sizing. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Optimize Phase* (Waste & Elasticity) | [sec5d-zombies-elasticity.html](./sec5d-zombies-elasticity.html) | 4 | **Ready** | Zero-risk waste waterfall (`gp2 → gp3`, zombie EBS, idle EIPs), stopped-VM persistent disk billing, `>= 40%` non-prod & storage estate cleanup with `0` SLA breaches, & usage-before-rate sequencing. |
| **6. FinOps Financial Concepts & Cost Management** | *Amortization Fundamentals* | [sec6a-amortization-focus.html](./sec6a-amortization-focus.html) | 4 | **Ready** | Isometric 12-month `BilledCost` (cash spike) vs. `EffectiveCost` (amortized run-rate) slicing, January invoice shock, multi-card FOCUS SQL debugging (`$4,200.00`, `6.67%` ESR), & CFO escalation. |
| **6. FinOps Financial Concepts & Cost Management** | *Fully Loaded Cost & Blended Rates* | [sec6b-rates-focus-ledger.html](./sec6b-rates-focus-ledger.html) | 4 | **Ready** | Clickable isometric stacks (Unblended, Blended, Amortized, Fully Loaded `$0.114/hr`), 2-row FOCUS ledger hunt (`Purchase` + `Unused`), CFO unit-cost config challenge, & blended rate distortion check. |
| **6. FinOps Financial Concepts & Cost Management** | *Business Case Example* (after *The Iron Triangle*) | `sec6c-iron-triangle-business-case.html` | 4 | **Planned** | Interactive Iron Triangle tradeoff simulator (Cost vs. Speed vs. Quality) + 3-Step Business Case ROI & payback challenge. |
| **6. FinOps Financial Concepts & Cost Management** | *Cloud Forecasting Challenges* (after *Chargeback vs. Showback Models*) | `sec6d-forecasting-variance.html` | 4 | **Planned** | Trend-based vs. driver-based forecasting with Crawl (`±20%`) / Walk (`±15%`) / Run (`±12%`) variance bands. |
| **6. FinOps Financial Concepts & Cost Management** | *Commitment Strategy Framework* (after SPs & GCP CUDs) | `sec6e-commitments-sp-cud.html` | 4 | **Planned** | 30-day Commitment Waterline ("Layer Cake") tuning Coverage %, Utilization %, ESR, and over-commitment waste across AWS SPs & GCP CUDs. |
| **7. FinOps Practitioner Certification Exam** | *(No separate lab needed)* | — | — | Skip | KodeKloud provides exam flipcards & mock exams; each lab's Step 4 `@media print` Takeaway Card doubles as a revision sheet. |
