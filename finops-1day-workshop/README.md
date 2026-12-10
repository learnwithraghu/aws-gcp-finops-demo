# 1-Day Virtual FinOps Practitioner Workshop

An end-to-end **1-day virtual live workshop** (`09:00 – 16:30`, 11 standalone interactive visual labs) mapped to the **KodeKloud FinOps Certified Practitioner (FOCP)** syllabus (`https://kodekloud.com/courses/finops-certified-practitioner`).

Every lab is a **100% standalone, zero-CDN, single-page HTML file** with 2.5D isometric visuals, definite per-step tasks, 4-option Visual Observation Checks, Predict-Before-Reveal gates, tactile hardening challenges with 3-tier hints, and a paired Instructor Guide.

---

## Full-Day Virtual Run-of-Show (`09:00 – 16:30`)

| Time | Duration | Session / Lab | KodeKloud FOCP Placement | Status | Instructor Guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `09:00–09:20` | 20m | **Kickoff & FinOps Framing** | Sec 1: *Why FinOps, Framework, State of FinOps, Day in the Life* | Live Talk | — |
| `09:20–09:40` | **20m** | **Lab 01**: [Principles, Personas & Maturity](./labs/lab-01-principles-personas-maturity.html) | Sec 2 & 3: *Principles, Personas & Crawl-Walk-Run* | **Ready** | [Guide 01](./instructor-guides/guide-01-principles-personas-maturity.md) |
| `09:40–10:00` | **20m** | **Lab 02**: [Tags, Labels & Activation Lag](./labs/lab-02-tagging-labels-activation-lag.html) | Sec 4: *AWS & GCP Cloud Cost Management Demos* | **Ready** | [Guide 02](./instructor-guides/guide-02-tagging-labels-activation-lag.md) |
| `10:00–10:25` | **25m** | **Lab 03** *(Tough Topic 1B)*: [Shared Costs, Showback & Chargeback](./labs/lab-03-shared-costs-showback-chargeback.html) | Sec 4 & 6: *Allocation + Showback vs. Chargeback* | **Ready** | [Guide 03](./instructor-guides/guide-03-shared-costs-showback-chargeback.md) |
| `10:25–10:40` | 15m | *Morning Break* | — | — | — |
| `10:40–10:55` | 15m | **Lifecycle Framing** | Sec 5: *Inform, Optimize, Operate Overview* | Live Talk | — |
| `10:55–11:20` | **25m** | **Lab 04**: [Anomaly Detective & Triage](./labs/lab-04-anomaly-detective-triage.html) | Sec 5: *Inform & Operate (Anomaly Management)* | **Ready** | [Guide 04](./instructor-guides/guide-04-anomaly-detective-triage.md) |
| `11:20–11:45` | **25m** | **Lab 05**: [Rightsizing, Elasticity & Zombies](./labs/lab-05-rightsizing-elasticity-zombies.html) | Sec 5: *Optimize Phase (Usage Optimization)* | **Ready** | [Guide 05](./instructor-guides/guide-05-rightsizing-elasticity-zombies.md) |
| `11:45–12:15` | **30m** | **Lab 06** *(Tough Topic 2A)*: [Amortization: Cash vs. Effective](./labs/lab-06-amortization-cash-vs-effective.html) | Sec 6: *Amortization Fundamentals* | **Ready** | [Guide 06](./instructor-guides/guide-06-amortization-cash-vs-effective.md) |
| `12:15–13:15` | 60m | *Lunch Break* | — | — | — |
| `13:15–13:40` | **25m** | **Lab 07** *(Tough Topic 2B)*: [Blended, Unblended & Fully Loaded](./labs/lab-07-blended-unblended-fully-loaded.html) | Sec 6: *Fully Loaded Cost & Blended Rates* | **Ready** | [Guide 07](./instructor-guides/guide-07-blended-unblended-fully-loaded.md) |
| `13:40–14:05` | **25m** | **Lab 08**: [Iron Triangle & Business Case](./labs/lab-08-iron-triangle-business-case.html) | Sec 6: *Iron Triangle + 3-Step Business Case* | **Ready** | [Guide 08](./instructor-guides/guide-08-iron-triangle-business-case.md) |
| `14:05–14:35` | **30m** | **Lab 09** *(Tough Topic)*: [Cloud Forecasting & Variance](./labs/lab-09-cloud-forecasting-variance.html) | Sec 6: *Cloud Forecasting Challenges* | **Ready** | [Guide 09](./instructor-guides/guide-09-cloud-forecasting-variance.md) |
| `14:35–14:50` | 15m | *Afternoon Break* | — | — | — |
| `14:50–15:20` | **30m** | **Lab 10** *(Tough Topic 3A)*: [Commitments & Waterline Basics](./labs/lab-10-commitments-waterline-basics.html) | Sec 6: *Commitment Discounts, SPs & GCP CUDs* | **Ready** | [Guide 10](./instructor-guides/guide-10-commitments-waterline-basics.md) |
| `15:20–15:55` | **35m** | **Lab 11** *(Tough Topic 3B + Capstone)*: [Commitment Portfolio Strategy (Capstone)](./labs/lab-11-commitments-portfolio-strategy.html) | Sec 6: *Rate Optimization & Commitment Strategy* | **Ready** | [Guide 11](./instructor-guides/guide-11-commitments-portfolio-strategy.md) |
| `15:55–16:30` | 35m | **FOCP Exam Strategy & Wrap-Up** | Sec 7: *Exam Details, Flipcards & Live Q&A* | Live Q&A | — |

---

## Virtual Facilitation Cadence (20–35 Min Per Lab)

1. **Share File (`1 min`)**: Drop the standalone `.html` file directly into Zoom/Teams chat (or link via GitHub Pages). Students double-click to open locally—zero installs, zero cloud credentials, works offline.
2. **Setup & Framing (`2 min`)**: Share your screen on Step 1 and state the single mental model before students begin.
3. **Solo / Breakout Hands-On (`12–18 min`)**: Let students work through Steps 1–6 using the Visual Observation Checks and 3-tier opt-in hints while you run the Zoom chat poll from the Instructor Guide.
4. **Live Debrief (`5–8 min`)**: Share your screen on Step 5 (Hardening Challenge), ask a student to explain *why* the trap failed, and walk through the Step 6 Transfer Check.

---

## Cross-Cloud FinOps Pipeline Diagrams (Draw.io Series)

For the **Kickoff & FinOps Framing** and **Lifecycle Framing** live talks, use the 5-stage progressive Draw.io architecture series showing how cross-cloud consolidation scales from **Crawl** to **Run** (AWS + GCP + Kubernetes + SaaS/AI Scopes):

- **All-in-One Presentation Deck (5 Tabs)**: [`diagrams/finops-cross-cloud-pipeline-series.drawio`](./diagrams/finops-cross-cloud-pipeline-series.drawio)
- **Presenter Talk Tracks & Scale Matrix**: [`diagrams/README.md`](./diagrams/README.md)
- **Individual Stage Files**:
  - Stage 1: [`stage-01-single-cloud-native.drawio`](./diagrams/stage-01-single-cloud-native.drawio) *(Single-Cloud Native · Crawl)*
  - Stage 2: [`stage-02-cross-cloud-focus-consolidation.drawio`](./diagrams/stage-02-cross-cloud-focus-consolidation.drawio) *(Cross-Cloud FOCUS · Crawl → Walk)*
  - Stage 3: [`stage-03-allocation-amortization-unit-economics.drawio`](./diagrams/stage-03-allocation-amortization-unit-economics.drawio) *(Allocation, Amortization & Unit Econ · Walk)*
  - Stage 4: [`stage-04-automated-governance-finops-as-code.drawio`](./diagrams/stage-04-automated-governance-finops-as-code.drawio) *(Automated Governance & FinOps-as-Code · Walk → Run)*
  - Stage 5: [`stage-05-enterprise-global-scale.drawio`](./diagrams/stage-05-enterprise-global-scale.drawio) *(Enterprise Global Scale & FinOps Scopes · Run)*
