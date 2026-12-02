# Instructor Guide — Lab 01: Principles, Personas & Maturity

## 1. Session Card
- **Workshop Slot**: `09:20 – 09:40` (**20 minutes** total: `2m` setup · `12m` hands-on · `6m` live debrief)
- **Lab File**: [lab-01-principles-personas-maturity.html](../labs/lab-01-principles-personas-maturity.html)
- **KodeKloud FOCP Alignment**: Section 2 (*FinOps Maturity Phases & Principles*) & Section 3 (*Building a FinOps Team & Personas*)
- **Core Mental Model**: *A small centralized FinOps team enables tooling, standards, and rate optimization, while Engineering, Product, and Finance share accountability for their own cloud usage.*

---

## 2. Why Students Get Stuck Here
1. **"FinOps = Finance Policing Engineers"**: Engineers assume FinOps means Finance approving Terraform PRs. Call out explicitly that manual gates destroy velocity and break the FinOps culture.
2. **"We Need to Be Run Everywhere"**: Students think Crawl-Walk-Run is an org-wide grade rather than a **per-capability** maturity progression.
3. **Core vs. Allied Persona Blur**: On the FOCP exam, students confuse Core Personas (Engineering, Finance, Procurement, Product, Execs) with Allied Personas (Security, ITAM, ITFM, ITSM, Sustainability).

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — Stakeholder Topology)**:
  - *Demo*: Toggle **Siloed Cloud** → **FinOps Collaborative Model** and pause to point out the animated emerald conduits connecting all 4 core personas to the FinOps Hub (`$100k → $74k`, `ESR 4% → 26%`).
  - *Observation Check Key*: **A** (*A central FinOps Hub coordinates rates while Engineering owns usage and architecture*).
- **Step 2 (Predict — Manual Approval Gate)**:
  - *Key*: **B** (*Deployment velocity collapses and engineers work around Finance*).
- **Step 3 (Guided Visual Task — Crawl → Walk → Run Staircase)**:
  - *Demo*: Click **Crawl**, **Walk**, and **Run** directly on the isometric platforms so students see KPIs tighten per stage.
  - *Observation Check Key*: **A** (*Allocation rises from 50% to 90%+ while forecast variance tightens from ±20% to ±12%*).
- **Step 4 (Predict — Core vs. Allied Personas)**:
  - *Key*: **B** (*ITAM, Security, and Sustainability are Allied Personas partnering on intersecting capabilities*).
- **Step 5 (Hardening Challenge — 4 Cross-Team Conflicts)**:
  - **Conflict 1 (Fragmented RIs)** → `FinOps + Procurement` + `Centralize SP/CUD buys`
  - **Conflict 2 (Idle Weekend Dev)** → `Engineering` + `Automate sleep schedules`
  - **Conflict 3 (+35% Margin Launch)** → `Product + Finance` + `Check unit cost & margin`
  - **Conflict 4 (28-day Late Leak)** → `FinOps + Engineering` + `Publish daily cost telemetry`
- **Step 6 (Transfer Check — Scaling FinOps)**:
  - *Key*: **A** (*Keep a small central FinOps team for enablement and rate strategy while embedding ownership into product squads*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **Before Step 2 (Poll)**: *"Quick chat poll: In your current company, if your cloud bill jumped +30% this month, who hears about it first — Engineering or Finance?"*
- **During Step 5 Debrief**: *"Why did we NOT choose 'Cut production nodes 35%' for Conflict 3? Because higher spend paired with higher revenue and lower unit cost is healthy scaling!"*

---

## 5. FOCP Exam Tie-In
- ~30% of FOCP exam questions test the **6 FinOps Principles**, **Core vs. Allied Personas**, and **Crawl-Walk-Run** framing. Memorize: *Centralized rate buying + decentralized usage ownership + business value drives decisions.*
