# FinOps Visual Lab — KodeKloud FOCP Placement Guide

Every HTML lab in `finops-lab/` is a **100% standalone, zero-CDN, single-page interactive lab** built with 2.5D isometric visuals, definite per-step tasks with visual observation checks, Predict-Before-Reveal gates, tactile hardening challenges with 3-tier hints, and printable Takeaway Reference Cards.

Designed to drop directly after matching lessons in the **KodeKloud Prep Course — FinOps Certified Practitioner (FOCP)** (`https://kodekloud.com/courses/finops-certified-practitioner`), with **zero cross-lab links or shared hub required**.

---

## Syllabus Placement Map (KodeKloud Sections 1–7)

| KodeKloud Section | Target Placement (After Lesson) | Lab File | Status | What the Interactive Lab Hardens |
| :--- | :--- | :--- | :--- | :--- |
| **1. Introduction to FinOps** | *(No interactive lab needed)* | — | Skip | Short onboarding concepts (*Why FinOps*, *State of FinOps*, *Day in the Life*) work well with video + flashcards. |
| **2. FinOps Framework & 3. FinOps Personas** | *FinOps Personas Real World Scenarios* | `sec2-principles-personas.html` | **Planned** | Interactive Persona-to-Action & Principle triage across Crawl / Walk / Run maturity (~30% of FOCP exam conceptual weight). |
| **4. Cloud Cost Management** | *How to Start Managing Your GCP Cloud Cost (Demo)* | [sec4-tagging-allocation.html](./sec4-tagging-allocation.html) | **Ready** | AWS Cost Allocation Tags (case sensitivity & forward-only activation lag), GCP Labels & Project/Folder hierarchy, Showback/Chargeback splits, & clickable HCL token fixes. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Inform Phase Overview* | [sec5-anomaly-detective.html](./sec5-anomaly-detective.html) | **Ready** | Static vs. DoD % vs. Same-Weekday + $ Floor detection, hourly curve forensics (retry loops, BigQuery scans, idle GPUs), & 3-click root-cause drill-down. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Optimize Phase* | [sec5-rightsizing-elasticity.html](./sec5-rightsizing-elasticity.html) | **Ready** | P95/P99 telemetry vs. 24h average OOM traps, zero-risk zombie cleanup & `gp2 → gp3`, stopped-VM storage persistence, & fleet optimization under SLA constraints. |
| **6. FinOps Financial Concepts & Cost Management** | *Business Case Example* (after *The Iron Triangle*) | `sec6-iron-triangle-business-case.html` | **Planned** | Interactive Iron Triangle tradeoff simulator (Cost vs. Speed vs. Quality) + 3-Step Business Case ROI & payback challenge. |
| **6. FinOps Financial Concepts & Cost Management** | *Fully Loaded Cost & Blended Rates* (after *Amortization Fundamentals*) | [sec6-amortization-cloud-bill.html](./sec6-amortization-cloud-bill.html) | **Ready** | Isometric Cash (`BilledCost`) vs. Amortized (`EffectiveCost`) slicing, Unblended vs. Blended vs. Amortized vs. Fully Loaded rates, FOCUS ledger hunt, & clickable-token SQL debugging. |
| **6. FinOps Financial Concepts & Cost Management** | *Cloud Forecasting Challenges* (after *Chargeback vs. Showback Models*) | `sec6-forecasting-chargeback.html` | **Planned** | Trend-based vs. driver-based forecasting with Crawl (±20%) / Walk (±15%) / Run (±12%) variance bands + Showback vs. Chargeback maturity triage. |
| **6. FinOps Financial Concepts & Cost Management** | *Commitment Strategy Framework* (after SPs & GCP CUDs) | `sec6-commitments-sp-cud.html` | **Planned** | 30-day Commitment Waterline ("Layer Cake") tuning Coverage %, Utilization %, ESR, and over-commitment waste across AWS SPs & GCP CUDs. |
| **7. FinOps Practitioner Certification Exam** | *(No separate lab needed)* | — | Skip | KodeKloud provides exam flipcards & mock exams; each lab's Step 6 `@media print` Takeaway Card doubles as a revision sheet. |
