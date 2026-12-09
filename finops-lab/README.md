# FinOps Visual Lab — KodeKloud FOCP Placement Guide

Every HTML lab in `finops-lab/` is a **100% standalone, zero-CDN, single-page interactive lab** capped strictly at **4 topics (Steps 1–4)** with enforced sequential progression (learners must complete each step before advancing):
1. **Guided Visual Task** (`Act → Observe → Answer` with a 4-option Visual Observation Check)
2. **Predict-Before-Reveal / Visual Verification**
3. **Hardening Challenge** (all interactive fix cards visible simultaneously, live isometric stage updates, itemized diagnostics, & 3-tier opt-in hints)
4. **Transfer Check & Printable Takeaway Card** (`@media print`-ready + **Restart lab**)

Designed to drop directly between matching lessons in the **KodeKloud Prep Course — FinOps Certified Practitioner (FOCP)** (`https://kodekloud.com/courses/finops-certified-practitioner`), with **zero cross-lab links or shared hub required**.

---

## Syllabus Placement Map (KodeKloud Sections 1–7)

| KodeKloud Section | Place After Topic | Place Before Topic | Lab File | Topics | Status | What the Interactive Lab Hardens |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **1. Introduction to FinOps** | *(No lab needed — spans `Course Introduction` → `Quiz - Introduction to FinOps`)* | — | — | — | Skip | Short onboarding concepts (*Why FinOps ?*, *State Of FinOps*, *Day in the Life*) work well with video + quiz. |
| **2. FinOps Framework & 3. FinOps Personas** | *FinOps Personas - Real-World Scenarios* | *Quiz - FinOps Personas* | `sec2-principles-personas.html` | 4 | **Planned** | Interactive Persona-to-Action & Principle triage across Crawl / Walk / Run maturity (~30% of FOCP exam conceptual weight). |
| **4. Cloud Cost Management** | *Demo: How to Start Managing Your GCP Cloud Cost?* | *Getting Started with Azure Cloud Management* | [sec4a-tagging-labels.html](./sec4a-tagging-labels.html) | 4 | **Ready** | Drain unallocated pillars, Day-0 forward-only tag activation lag, fixing 3 broken multi-line HCL tag/label blocks (`team` casing & GCP lowercase regex), & CI `default_tags` guardrails. |
| **4. Cloud Cost Management** | *Game - Azure Cost Optimization Puzzle* | *Quiz - Cloud Cost Management* | [sec4b-shared-cost-allocation.html](./sec4b-shared-cost-allocation.html) | 4 | **Ready** | Even vs. proportional shared EKS/NAT splits, AWS tag sprawl vs. GCP project hierarchy boundaries, 3-policy Showback/Chargeback configuration (`Data <= $800`), & rollout readiness. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Inform Phase Overview* | *FinOps Optimize Phase* | [sec5a-anomaly-detection.html](./sec5a-anomaly-detection.html) | 4 | **Ready** | Static vs. DoD % vs. Same-Weekday baselines, `% + $` impact floor trap across Dev/Prod, zero-fatigue threshold tuning (`2/2` leaks, `0` noise), & owner-routed Slack alerts. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Optimize Phase* | *Lab 5D (`sec5d-zombies-elasticity.html`)* / *FinOps Operate Phase* | [sec5c-rightsizing-telemetry.html](./sec5c-rightsizing-telemetry.html) | 4 | **Ready** | P95/P99 telemetry headroom vs. 85% risk line, `02:00 UTC` 24h-average OOM trap, rightsizing a 4-workload fleet by `>= 35%` with `0` OOMs, & Graviton/ARM sizing. |
| **5. Inform, Optimize, and Operate Phase** | *Lab 5C (`sec5c-rightsizing-telemetry.html`)* *(after FinOps Optimize Phase)* | *FinOps Operate Phase* | [sec5d-zombies-elasticity.html](./sec5d-zombies-elasticity.html) | 4 | **Ready** | Zero-risk waste waterfall (`gp2 → gp3`, zombie EBS, idle EIPs), stopped-VM persistent disk billing, `>= 40%` non-prod & storage estate cleanup with `0` SLA breaches, & usage-before-rate sequencing. |
| **5. Inform, Optimize, and Operate Phase** | *FinOps Operate Phase* | *TechNova Solutions AWS Cloud Adoption Journey* | [sec5b-anomaly-forensics.html](./sec5b-anomaly-forensics.html) | 4 | **Ready** | Hourly curve forensics (retry loops, unpartitioned BigQuery scans, idle GPUs), weekend plateau diagnosis, `<= 3`-click root-cause drill-down + `maximum_bytes_billed` fix. |
| **6. FinOps Financial Concepts & Cost Management** | *Amortization Fundamentals* | *Fully-loaded Cost & Blended Rates* | [sec6a-amortization-focus.html](./sec6a-amortization-focus.html) | 4 | **Ready** | Isometric 12-month `BilledCost` (cash spike) vs. `EffectiveCost` (amortized run-rate) slicing, January invoice shock, multi-card FOCUS SQL debugging (`$4,200.00`, `6.67%` ESR), & CFO escalation. |
| **6. FinOps Financial Concepts & Cost Management** | *Fully-loaded Cost & Blended Rates* | *Game - Kubecost FinOps Detective* | [sec6b-rates-focus-ledger.html](./sec6b-rates-focus-ledger.html) | 4 | **Ready** | Clickable isometric stacks (Unblended, Blended, Amortized, Fully Loaded `$0.114/hr`), 2-row FOCUS ledger hunt (`Purchase` + `Unused`), CFO unit-cost config challenge, & blended rate distortion check. |
| **6. FinOps Financial Concepts & Cost Management** | *Business Case Example* | *Quiz - FinOps Financial Concepts & Cost Management - 1* | `sec6c-iron-triangle-business-case.html` | 4 | **Planned** | Interactive Iron Triangle tradeoff simulator (Cost vs. Speed vs. Quality) + 3-Step Business Case ROI & payback challenge. |
| **6. FinOps Financial Concepts & Cost Management** | *Cloud Forecasting Challenges* | *Understanding Commitment-Based Discounts* | `sec6d-forecasting-variance.html` | 4 | **Planned** | Trend-based vs. driver-based forecasting with Crawl (`±20%`) / Walk (`±15%`) / Run (`±12%`) variance bands. |
| **6. FinOps Financial Concepts & Cost Management** | *Commitment Strategy Framework* | *Quiz - FinOps Financial Concepts & Cost Management - 2* | `sec6e-commitments-sp-cud.html` | 4 | **Planned** | 30-day Commitment Waterline ("Layer Cake") tuning Coverage %, Utilization %, ESR, and over-commitment waste across AWS SPs & GCP CUDs. |
| **7. FinOps Practitioner Certification Exam** | *(No separate lab needed — use Step 4 `@media print` Takeaway Cards before `FinOps Mock Exam - 1` & `2`)* | — | — | — | Skip | KodeKloud provides *Game - FinOps Exam Flipcards* and *FinOps Mock Exam - 1 & 2*; each lab's Step 4 Takeaway Card doubles as a revision sheet. |

---

## Full Syllabus Insertion Guide (Sections 1–7)

Exact topic-by-topic course sequence from `https://kodekloud.com/courses/finops-certified-practitioner` showing the precise insertion slot (`▶ Lab`) for each interactive lab:

### Section 1: Introduction to FinOps
1. Course Introduction
2. Why FinOps ?
3. FinOps Framework
4. State Of FinOps
5. What does a FinOps Practitioner do?
6. A Day in the Life of a FinOps Practitioner?
7. Finops Certifications
8. Quiz - Introduction to FinOps
9. How to Reach Out to KodeKloud and Engage with the Community

### Section 2: FinOps Framework
1. FinOps Maturity Framework: Key Phases
2. FinOps Principles
3. FinOps Principles in Depth
4. Applying FinOps Principles on AWS – Real-World Practices
5. Game - FinOps Principles
6. Quiz - FinOps Framework

### Section 3: FinOps Personas
1. Introduction to FinOps Personas
2. Core Persona
3. Allied Personas
4. Benefits of FinOps to Different Personas
5. FinOps Personas - Real-World Scenarios
- **▶ Lab (Planned)**: `sec2-principles-personas.html` *(4 topics — reinforces Framework Principles + Personas before the quiz)*
6. Quiz - FinOps Personas
7. Game - FinOps City: Match & Solve

### Section 4: Cloud Cost Management
1. Introducing Simple Cloud Cost Management
2. Game - FinOps CloudBill Game
3. Getting Started with AWS Cloud management
4. Demo: Getting started with AWS Cloud management
5. How to Start Managing Your GCP Cloud Cost?
6. Demo: How to Start Managing Your GCP Cloud Cost?
- **▶ Lab 4A (Ready)**: [sec4a-tagging-labels.html](./sec4a-tagging-labels.html) *(4 topics — AWS Tags, GCP Labels, Activation Lag & HCL Fixes)*
7. Getting Started with Azure Cloud Management
8. Game - Azure Cost Optimization Puzzle
- **▶ Lab 4B (Ready)**: [sec4b-shared-cost-allocation.html](./sec4b-shared-cost-allocation.html) *(4 topics — Shared Costs, Hierarchy & Showback/Chargeback)*
9. Quiz - Cloud Cost Management

### Section 5: Inform, Optimize, and Operate Phase
1. FinOps Inform Phase Overview
- **▶ Lab 5A (Ready)**: [sec5a-anomaly-detection.html](./sec5a-anomaly-detection.html) *(4 topics — Anomaly Detection & Alert Thresholds)*
2. FinOps Optimize Phase
- **▶ Lab 5C (Ready)**: [sec5c-rightsizing-telemetry.html](./sec5c-rightsizing-telemetry.html) *(4 topics — Telemetry Rightsizing & P95/P99 Headroom)*
- **▶ Lab 5D (Ready)**: [sec5d-zombies-elasticity.html](./sec5d-zombies-elasticity.html) *(4 topics — Zombie Cleanup, Storage Upgrades & Non-Prod Elasticity)*
3. FinOps Operate Phase
- **▶ Lab 5B (Ready)**: [sec5b-anomaly-forensics.html](./sec5b-anomaly-forensics.html) *(4 topics — Hourly Curve Forensics & Root-Cause Triage)*
4. TechNova Solutions AWS Cloud Adoption Journey
5. Game - FinOps Journey Simulation
6. Quiz - Inform, Optimize and Operate Phase

### Section 6: FinOps Financial Concepts & Cost Management
1. The Iron Triangle: Core Trade-off Framework
2. Amortization Fundamentals
- **▶ Lab 6A (Ready)**: [sec6a-amortization-focus.html](./sec6a-amortization-focus.html) *(4 topics — Amortization: Cash vs. Effective Cost & FOCUS SQL)*
3. Fully-loaded Cost & Blended Rates
- **▶ Lab 6B (Ready)**: [sec6b-rates-focus-ledger.html](./sec6b-rates-focus-ledger.html) *(4 topics — Blended, Unblended, Fully Loaded Rates & FOCUS Ledger)*
4. Game - Kubecost FinOps Detective
5. Chargeback vs Showback Models
6. Business Case Building - 3-Step Process
7. Business Case Example
- **▶ Lab 6C (Planned)**: `sec6c-iron-triangle-business-case.html` *(4 topics — Iron Triangle & 3-Step Business Case ROI)*
8. Quiz - FinOps Financial Concepts & Cost Management - 1
9. Cloud Forecasting Challenges
- **▶ Lab 6D (Planned)**: `sec6d-forecasting-variance.html` *(4 topics — Trend vs. Driver-Based Forecasting & Variance Bands)*
10. Understanding Commitment-Based Discounts
11. Compute Savings Plans
12. Committed Use Discounts (GCP)
13. Rate Optimization Strategies
14. Commitment Strategy Framework
- **▶ Lab 6E (Planned)**: `sec6e-commitments-sp-cud.html` *(4 topics — Commitment Waterline, Coverage, Utilization & ESR)*
15. Quiz - FinOps Financial Concepts & Cost Management - 2

### Section 7: FinOps Practitioner Certification Exam
1. FinOps Practitioner Certification Exam Details
2. Game - FinOps Exam Flipcards
3. FinOps Mock Exam - 1
4. FinOps Mock Exam - 2
