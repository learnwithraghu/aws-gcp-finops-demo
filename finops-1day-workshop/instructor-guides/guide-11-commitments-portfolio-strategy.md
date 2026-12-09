# Instructor Guide — Lab 11: Commitment Portfolio Strategy (Capstone)

## 1. Session Card
- **Workshop Slot**: `15:20 – 15:55` (**35 minutes** total: `4m` setup · `21m` hands-on · `10m` capstone debrief — *Tough Topic 3B + Capstone*)
- **Lab File**: [lab-11-commitments-portfolio-strategy.html](../labs/lab-11-commitments-portfolio-strategy.html)
- **KodeKloud FOCP Alignment**: Section 6 (*Rate Optimization Strategy — Portfolio Layering, Centralization, Laddering & Spot*)
- **Core Mental Model**: *Run-grade FinOps builds a centralized, quarterly-laddered "Layer Cake" portfolio—pairing 3-yr Flexible commitments for Core, 1-yr Flexible for Mid-Tier, Spot for stateless batch, and On-Demand for burst—managed by ESR and amortized into rolling forecasts.*

---

## 2. Why Students Get Stuck Here
1. **All-or-Nothing Commitment Thinking**: Teams try to cover an entire `$100k/mo` fleet with one single contract type, missing how stacking 3-yr, 1-yr, Spot, and On-Demand layers unlocks `41.9%` ESR safely.
2. **Account Silos vs. Centralized Pooling**: Engineering managers ask to buy SPs/CUDs inside individual accounts, forfeiting AWS Organization / GCP Billing Account pooling that floats surplus commitments across teams.
3. **Spot on Stateful Workloads**: Drawn by `70%` discounts, teams put single-node stateful databases or non-checkpointed prod services on Spot VMs, breaking `99.99%` SLAs.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — The Portfolio "Layer Cake")**:
  - *Demo*: Click **1) 100% On-Demand** (`$100,000/mo`, `0.0%` ESR), **2) Single 1-Yr Core SP** (`$86,000/mo`, `14.0%` ESR), and **3) Run Layer Cake** (`$58,100/mo`, **`41.9%` ESR**, `95%` Coverage, `100%` Util).
  - *Observation Check Key*: **A** (*Layering 3-yr Core, 1-yr Mid, Spot batch, and OD buffer drops spend from `$100k` to `$58.1k` (`41.9%` ESR)*).
- **Step 2 (Predict — Centralized FinOps Buying)**:
  - *Key*: **B** (*Centralized FinOps buying pools commitments across accounts, floating Squad A's `$15k` surplus to cover Squad B*).
- **Step 3 (Guided Visual Task — Laddered Expirations vs. Big-Bang Cliff)**:
  - *Demo*: Toggle **1) Big-Bang 3-Yr Cliff** (`0%/yr` exit ramp, Q13 price shock) vs **2) Quarterly Ladder** (`25%/yr` exit ramp, smooth refresh).
  - *Observation Check Key*: **A** (*Laddering splits one 3-yr cliff into staggered tranches, creating a `25%/yr` exit ramp without renewal shocks*).
- **Step 4 (Predict — Spot vs. Stateful Production SLA)**:
  - *Key*: **B** (*Keep stateless batch on Spot (`70%` off) and cover the stateful Payments DB with steady 1-yr/3-yr commitments*).
- **Step 5 (Capstone Hardening Challenge — Architect the `$100k/mo` Portfolio)**:
  - *Exact Winning Portfolio*:
    1. **Core Layer (`$50k/mo`, 50% ARM shift M6)**: `3-yr Compute SP / Flex CUD (46%)` (`$27,000/mo`, `50%` 3-yr lock)
    2. **Mid-Tier Layer (`$30k/mo`, CFO 3-yr cap <= 50%)**: `1-yr Compute SP / Flex CUD (28%)` (`$21,600/mo`, `0%` added 3-yr lock)
    3. **Peak & Batch (`$15k` stateless + `$5k` stateful burst)**: `Spot Batch $15k (70%) + OD Burst $5k` (`$9,500/mo`, `SLA OK`)
    4. **Governance & Purchasing**: `Centralized Pool + Quarterly Ladder` (`$0` penalty, `Gov OK`)
  - *Verified Result*: **`$58,100/mo`** effective spend, **`41.9%` ESR** (`>= 40%`), **`100.0%` Utilization** (`>= 98%`), **`50%` 3-yr lock** (`<= 50%`), **zero SLA/Gov failures**.
- **Step 6 (Capstone Transfer Check — Full-Loop FinOps)**:
  - *Key*: **B** (*Rightsize first, manage a centralized laddered portfolio by ESR, and amortize commitments into rolling forecasts*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **At Step 3**: *"If your company bought all its 3-year RIs in December 2023 and your product architecture changed in 2025, how much flexibility did you have? None until December 2026! That's why Run teams ladder quarterly."*
- **At Step 5 (Capstone Debrief)**: *"Look at how all 11 labs converged here: Step 5 required Usage optimization awareness (no zombies), ARM flexibility (Compute SP/Flex CUD), CFO risk caps (`<= 50%` 3-yr), Iron Triangle SLA protection (no Spot on stateful burst), and Centralized Governance."*

---

## 5. FOCP Exam Tie-In
- Capstone synthesis across the syllabus: **Centralized Rate Management** (shared discount pooling across AWS OUs / GCP Billing Accounts), **Portfolio Layering** (`3-yr` + `1-yr` + `Spot` + `OD`), **Laddered Expiration Schedules**, and linking **EffectiveCost** into monthly driver-based forecasts.
