# Instructor Guide — Lab 03: Shared Costs, Showback & Chargeback

## 1. Session Card
- **Workshop Slot**: `10:00 – 10:25` (**25 minutes** total: `2m` setup · `15m` hands-on · `8m` live debrief)
- **Lab File**: [lab-03-shared-costs-showback-chargeback.html](../labs/lab-03-shared-costs-showback-chargeback.html)
- **KodeKloud FOCP Alignment**: Section 4 (*Shared Cost Allocation*) & Section 6 (*Chargeback vs. Showback Models*)
- **Core Mental Model**: *Shared costs must follow real consumption drivers (telemetry or proportional spend)—and organizations should build trust with Showback before enforcing General Ledger Chargeback.*

---

## 2. Why Students Get Stuck Here
1. **"Even Split Is Fair Because Everyone Uses the Cluster"**: Engineers underappreciate how a `$2,000` flat split doubles a `$2,000` small team's bill (`+100%`) and drives them to build shadow clusters.
2. **Showback vs. Chargeback Confusion**: Many students think Showback means "no action is taken." Emphasize that Showback drives **15–20% behavioral cost savings** just from visibility, without requiring Finance General Ledger integration.
3. **Why Chargeback Fails Early**: Debiting budgets when `40%+` of spend is unallocated causes endless disputes between Finance and Engineering.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — Shared Platform Split)**:
  - *Demo*: Click **Even Split** → **Proportional to Spend** → **Telemetry-Based (60/30/10)** and watch Data's amber block shrink from `$2,000` to `$600`.
  - *Observation Check Key*: **A** (*Data's shared fee drops by `$1,400`, falling from `$2,000` (Even) down to `$600` (Telemetry)*).
- **Step 2 (Predict — Small-Team Revolt)**:
  - *Key*: **B** (*The small Data team spins up their own unshared shadow cluster to dodge the +100% tax*).
- **Step 3 (Guided Visual Task — Showback vs. Chargeback Ledger Flow)**:
  - *Demo*: Toggle **Showback** → **Chargeback** and point to the 3rd isometric node (`General Ledger Budget Debit`) lighting up amber alongside `90%+` required tag accuracy.
  - *Observation Check Key*: **A** (*Chargeback activates the Finance General Ledger Budget Debit stage and demands 90%+ allocation accuracy*).
- **Step 4 (Predict — Premature Chargeback)**:
  - *Key*: **B** (*Teams dispute inaccurate General Ledger debits and lose trust because unallocated data is unreliable*).
- **Step 5 (Hardening Challenge — Policy Builder)**:
  - `Shared K8s Pool ($4,000)` → **Telemetry** (Data = `$400`)
  - `Enterprise Support ($2,000)` → **Proportional** (Data = `$333`)
  - `Crawl Division (58% tagged)` → **Showback**
  - `Run Division (94% tagged)` → **Chargeback**
  - *Result*: `Unallocated = $0`, `Data Shared = $733 (<= $800)`.
- **Step 6 (Transfer Check — Rollout Roadmap)**:
  - *Key*: **A** (*Launch Showback first to build visibility and data trust, then move mature teams to Chargeback later*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **Before Step 3 (Poll)**: *"Who here currently uses Showback, Chargeback, or 'Central IT pays everything and nobody sees their bill'? Drop 1, 2, or 3 in chat!"*
- **During Step 5 Debrief**: *"Notice why we picked Telemetry for K8s ($400 for Data) and Proportional for Enterprise Support ($333): AWS/GCP Enterprise Support bills as a percentage of cloud spend, so spend ratio is its true driver."*

---

## 5. FOCP Exam Tie-In
- Frequently tested on the FOCP exam: **Showback vs. Chargeback** definitions, **Allocation** of shared costs (telemetry/proportional vs. fixed/even), and why Crawl organizations begin with **Showback**.
