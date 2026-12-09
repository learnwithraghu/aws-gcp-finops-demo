# Instructor Guide — Lab 10: Commitments & Waterline Basics

## 1. Session Card
- **Workshop Slot**: `14:50 – 15:20` (**30 minutes** total: `4m` setup · `18m` hands-on · `8m` live debrief — *Tough Topic 3A*)
- **Lab File**: [lab-10-commitments-waterline-basics.html](../labs/lab-10-commitments-waterline-basics.html)
- **KodeKloud FOCP Alignment**: Section 6 (*Rate Optimization — Commitment Discounts, AWS SPs & GCP CUDs*)
- **Core Mental Model**: *Usage optimization always precedes rate optimization; maximize Effective Savings Rate (ESR) by committing flexible instruments to your steady baseline trough (~100% Utilization) rather than chasing 100% peak Coverage.*

---

## 2. Why Students Get Stuck Here
1. **Chasing 100% Coverage**: Engineers assume higher Coverage % always equals lower bills, overlooking that paying `$0.72` per unused weekend hour drags `100%` Coverage (`12.0%` ESR) well below `66.7%` Coverage (`18.7%` ESR).
2. **Higher Headline Discount = Better Deal**: Students gravitate toward `37%`–`60%` EC2 Instance SP / GCP Resource-based CUDs without seeing how an x86-to-ARM migration (`m6i → m6g` / `n2 → t2a`) strands locked capacity at `0%` Utilization.
3. **Committing Before Cleaning Zombies**: Signing a 12-month contract on an unoptimized `$100/hr` fleet locks in `$14.40/hr` (`$10,512/mo`) of zombie spend even if the idle instances are terminated the next day.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — The Commitment Waterline)**:
  - *Demo*: Click **1) Under-Commit (`$30/hr`)** (`33.3%` Cov, `100.0%` Util, `9.3%` ESR), **2) Baseline (`$60/hr`)** (`66.7%` Cov, `100.0%` Util, `18.7%` ESR), and **3) Peak (`$110/hr`)** (`100.0%` Cov, `81.8%` Util, `12.0%` ESR, `$100.8/wk` unused fee).
  - *Observation Check Key*: **A** (*Peak `$110/hr` hits `100%` Coverage but drops Utilization to `81.8%` and lowers ESR to `12.0%` vs `18.7%` at Baseline*).
- **Step 2 (Predict — The 100% Coverage Trap)**:
  - *Key*: **B** (*`66.7%` Coverage at `100%` Utilization wins (`18.7%` vs `12.0%` ESR) because unused fees erase peak discounts*).
- **Step 3 (Guided Visual Task — AWS SP/RI vs. GCP CUDs)**:
  - *Demo*: Click all 4 towers (`AWS Compute SP 28%`, `AWS Instance SP 37%`, `GCP Flex CUD 28%`, `GCP Resource CUD 37%`) to show flexible options surviving at `100%` Util during an x86→ARM shift while locked options strand to `0%` Util.
  - *Observation Check Key*: **A** (*Compute SP and GCP Flexible CUD trade `~9%` discount for cross-family agility, staying `100%` utilized across ARM shifts*).
- **Step 4 (Predict — Usage Before Rate Optimization)**:
  - *Key*: **B** (*Rightsize the `$20/hr` zombies first, then commit `$80/hr`—dropping cost to `$57.60/hr` instead of locking in `$72/hr`*).
- **Step 5 (Hardening Challenge — Optimize Fleet Across 40% ARM Migration)**:
  - *Exact Winning Settings*:
    1. **Pre-Commit Rightsizing**: `Rightsize First (-$10/hr zombies)`
    2. **Commitment Instrument**: `Compute SP / Flex CUD (28%, ARM-safe)`
    3. **Waterline**: `$60/hr`
  - *Result*: **`$73.20/hr`** effective rate (`<= $73.50` gate), **`100.0%`** Utilization (`>= 98%`), **`66.7%`** Coverage, **`18.7%`** ESR, and **zero ARM stranding**. Point out why `$70/hr` fails (`95.9%` Utilization and `$73.26/hr` cost).
- **Step 6 (Transfer Check — Rate Strategy Playbook)**:
  - *Key*: **B** (*Rightsize waste first, commit flexible SPs/CUDs to the steady baseline, and maximize ESR without unused waste*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **At Step 2**: *"Quick poll in chat: if your manager demands '100% Savings Plan Coverage' across a 7-day workload with 40% lower weekend traffic, what happens to your Effective Savings Rate?"*
- **At Step 5**: *"Why does raising the waterline from `$60/hr` to `$70/hr` actually increase the average hourly bill from `$73.20` to `$73.26`? Because `5/7 = 71.4%` weekday coverage does not offset paying `72%` on unused Sat/Sun hours!"*

---

## 5. FOCP Exam Tie-In
- Memorize the three commitment KPIs—**Coverage %**, **Utilization %**, and **Effective Savings Rate (ESR)**—plus the AWS↔GCP rosetta (**Compute SP ↔ Spend-based Flexible CUD**; **EC2 Instance SP / Standard RI ↔ Resource-based CUD**) and why **Usage Optimization precedes Rate Optimization**.
