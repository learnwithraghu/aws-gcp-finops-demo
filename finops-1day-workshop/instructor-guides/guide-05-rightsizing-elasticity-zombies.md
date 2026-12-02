# Instructor Guide — Lab 05: Rightsizing, Elasticity & Zombies

## 1. Session Card
- **Workshop Slot**: `11:20 – 11:45` (**25 minutes** total: `3m` setup · `16m` hands-on · `6m` live debrief)
- **Lab File**: [lab-05-rightsizing-elasticity-zombies.html](../labs/lab-05-rightsizing-elasticity-zombies.html)
- **KodeKloud FOCP Alignment**: Section 5 (*Optimize Phase — Usage Optimization: Rightsizing, Elasticity & Zombies*)
- **Core Mental Model**: *Harvest zero-risk zombie storage, idle IPs, gp3 upgrades, and non-prod parking first; size production to P95/P99 burst ceilings; and always optimize usage BEFORE buying Savings Plans or CUDs.*

---

## 2. Why Students Get Stuck Here
1. **"Stopped Means `$0`"**: Engineers park an EC2/GCE VM for nights & weekends expecting a `70%` drop on the entire instance line item—forgetting that attached EBS (`$50/mo` for `500 GB gp2`) stays `100%` billed while stopped.
2. **Blind Average-CPU Rightsizing**: Recommender tools flagged solely on `24h` average (`12% CPU`, `22% RAM`) miss `02:00 UTC` ETL memory spikes (`15.1 GB`), crashing production batch jobs with OOM kills.
3. **Commitments Before Cleanup**: Teams eager for quick rate wins buy 3-year RIs/SPs on top of orphaned resources and unparked Dev environments.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — Isometric Compute & Storage Rig)**:
  - *Demo*: Change **Machine Shape**, toggle **50h/wk Dev Park (30%)**, and click **gp3 ($80)**. Point out how the compute cube shrinks `70%` while the EBS storage block never shrinks from stopping compute.
  - *Observation Check Key*: **A** (*Compute cost shrinks `70%` under `50h/wk` Dev Park while the attached EBS block stays billed at `100%`*).
- **Step 2 (Predict — Average-CPU Rightsizing Trap)**:
  - *Key*: **B** (*Downsizing to `8 GB` triggers an Out-of-Memory crash at `02:00 UTC` when nightly ETL peaks at `15.1 GB`*).
- **Step 3 (Guided Visual Task — Zero-Risk Savings Waterfall)**:
  - *Demo*: Toggle all 4 hygiene items (`Zombie EBS -$200`, `Idle EIPs -$21.90`, `gp2→gp3 -$100`, `Park Dev -$196.22`). Highlight `$518.12/mo` (`51.8%`) recovered with zero Prod architecture changes.
  - *Observation Check Key*: **A** (*Zero-risk cleanup of zombies, idle IPs, `gp3`, and Dev parking trims `$518.12/mo` (`51.8%`) untouched by Prod*).
- **Step 4 (Predict — Stopped VM Storage Persistence)**:
  - *Key*: **B** (*`$71.02/mo` — compute drops `70%` to `$21.02` while attached EBS stays billed `100%` at `$50.00/mo`*).
- **Step 5 (Hardening Challenge — 6-Group Cloud Fleet Workbench)**:
  - *Optimal Clean Solution (`$767/mo`, `64.2%` saved, `0` breaches)*:
    - `api-prod` → **Migrate `m6g.large` ARM 24/7 (`$225`)** *(or Rightsize `m6i.large $280`; never Park Prod)*
    - `batch-etl-01` → **Run `c6i.2xlarge` 4h Nightly Window (`$99`)** *(never downsize to `8 GB`)*
    - `dev-sandbox` → **ARM `m6g.large` + Park 50h/wk (`$67`)**
    - `prod-ebs-pool` → **Migrate `gp2 → gp3` (`$320`)**
    - `unattached-ebs` → **Snapshot & Delete (`$42`)** *(or Delete `$0`)*
    - `idle-eips-snaps` → **Release EIPs & Prune Snaps (`$14`)**
- **Step 6 (Transfer Check — Usage Before Rate)**:
  - *Key*: **B** (*Eliminate zombies, rightsize on peak telemetry, and schedule non-prod BEFORE locking Savings Plans/CUDs*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **At Step 3**: *"Look at your own AWS/GCP environment—which of those 4 hygiene items (unattached EBS, idle EIPs, `gp2→gp3`, or weekend Dev parking) could your team ship tomorrow morning without a single change-advisory-board ticket?"*
- **At Step 5**: *"Who accidentally triggered an OOM kill on `batch-etl-01`? Raise your hand in chat—we intentionally put that trap there so nobody ships average-based downsizing to Prod."*

---

## 5. FOCP Exam Tie-In
- Usage Optimization in FOCP pairs **elasticity** (scaling/parking on schedules), **rightsizing** (using peak P95/P99 + memory telemetry), and **decommissioning unused resources** before executing **Rate Optimization** (RIs/SPs/CUDs).
