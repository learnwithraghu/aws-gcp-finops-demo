# Instructor Guide — Lab 07: Blended, Unblended & Fully Loaded Costs

## 1. Session Card
- **Workshop Slot**: `13:15 – 13:40` (**25 minutes** total: `3m` setup · `16m` hands-on · `6m` live debrief — *Tough Topic 2B*)
- **Lab File**: [lab-07-blended-unblended-fully-loaded.html](../labs/lab-07-blended-unblended-fully-loaded.html)
- **KodeKloud FOCP Alignment**: Section 6 (*Rate & Cost Accounting — Blended, Unblended, Net Amortized & Fully Loaded Costs*)
- **Core Mental Model**: *Never chargeback teams using Blended rates (which average your RIs across someone else’s On-Demand burst); use Net EffectiveCost for usage economics and Fully Loaded Cost (plus Support, SaaS, Licenses, and SRE overhead—never one-time credits) for SaaS margins.*

---

## 2. Why Students Get Stuck Here
1. **The "Blended" Name Trap**: Because "Blended" sounds friendly and normalized, teams assume it is the cleanest metric for chargeback—until Team Alpha's RI bill jumps `+33%` whenever Team Beta bursts On-Demand.
2. **Net vs. Gross Confusion**: Students forget that AWS EDP / GCP committed contract discounts lower `EffectiveCost` into **`Net EffectiveCost`**.
3. **Treating Promotional Credits as Steady-State COGS Savings**: One-time migration credits (like AWS MAP) temporarily shrink a quarter's invoice, creating fake gross margins if left inside unit cost models.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — Four Cost Lenses)**:
  - *Demo*: Click **1) Unblended** (`$60 / $100`), **2) Blended** (`$80 / $80`), **3) Net (-10% EDP)** (`$54 / $90 = $144`), and **4) Fully Loaded** (`+$46` overhead = `$190`, `+31.9%`).
  - *Observation Check Key*: **A** (*Blended pools rates to `$80` each, Net drops total to `$144` (`-10%` EDP), and Fully Loaded rises to `$190` (`+31.9%`)*).
- **Step 2 (Predict — Blended Dilution Surprise)**:
  - *Key*: **B** (*Alpha appears to jump from `$60` to `$80` (`+33%`) because Beta On-Demand hours dilute the pooled Blended Rate*).
- **Step 3 (Guided Visual Task — Stack Fully Loaded Layers)**:
  - *Demo*: Toggle all 4 overhead blocks (`Enterprise Support +$10k`, `Observability SaaS +$18k`, `3rd-Party Licenses +$12k`, `Platform SRE +$15k`) to climb from `$100k` (`$1.00/cust`) to `$155k` (`$1.55/cust`).
  - *Observation Check Key*: **A** (*Adding Support, SaaS, Licenses, and SRE shifts total cost from `$100k` to `$155k` (`$1.00 -> $1.55` per customer)*).
- **Step 4 (Predict — Recurring EDP vs. One-Time Credits)**:
  - *Key*: **B** (*Include the recurring `15%` EDP in `Net EffectiveCost`, and exclude the one-time `$20k` MAP credit from unit margins*).
- **Step 5 (Hardening Challenge — True SaaS Gross Margin Builder)**:
  - **Cloud Cost Lens**: `Net EffectiveCost`
  - **Include**: Net Cloud (`$90k`), Enterprise Support (`$9k`), Datadog + PagerDuty (`$16k`), Shared SRE (`$25k`)
  - **Exclude**: One-Time AWS MAP Migration Credit (`-$25k`)
  - **Target Output**: **`$140,000/mo`** COGS, **`$1.40/cust`**, **`33.3%`** Gross Margin (`$2.10` ARPU).
- **Step 6 (Transfer Check — Leadership COGS Formula)**:
  - *Key*: **B** (*Compute `Net EffectiveCost` plus Enterprise Support, SaaS tools, and SRE overhead—excluding one-time credits*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **At Step 2**: *"Imagine you bought Reserved Instances for your microservice last month, and your bill goes UP 33% because another org ran On-Demand GPUs. That’s why FinOps never allocates on AWS Blended Cost!"*
- **At Step 5**: *"Type in chat: if Datadog + Enterprise Support + SRE aren't in your Product P&L's COGS, which department ends up accidentally subsidizing your product margin?"*

---

## 5. FOCP Exam Tie-In
- Contrast **Unblended** (raw cash usage before pooling), **Blended** (averaged across consolidated billing family—avoid for chargeback), **Net Amortized / Effective** (reflects RIs/SPs + contract discounts), and **Fully Loaded Cost** (adds Support, 3rd-party licensing/SaaS, and people/SRE overhead).
