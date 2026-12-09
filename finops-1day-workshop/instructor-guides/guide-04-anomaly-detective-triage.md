# Instructor Guide — Lab 04: Anomaly Detective & Triage

## 1. Session Card
- **Workshop Slot**: `10:55 – 11:20` (**25 minutes** total: `3m` setup · `16m` hands-on · `6m` live debrief)
- **Lab File**: [lab-04-anomaly-detective-triage.html](../labs/lab-04-anomaly-detective-triage.html)
- **KodeKloud FOCP Alignment**: Section 5 (*Inform & Operate — Cost Anomaly Management*)
- **Core Mental Model**: *Good anomaly detection pairs Same-Weekday seasonality with a composite percentage AND minimum dollar floor, then routes hourly alerts directly to the owning squad.*

---

## 2. Why Students Get Stuck Here
1. **Monday Batch False Positives**: Teams love Day-over-Day `%` checks until Sunday (`$620`) jumps to a normal Monday batch run (`$1,550`, `+150%`) and wakes up on-call engineers every Monday morning.
2. **Small Account vs. Prod Materiality Blindness**: Engineers assume `+15%` is always small—forgetting that `+15%` on an `$8,000/day` Prod account burns `$36,000/month`, whereas `+100%` on a `$12/day` Dev account is `$12`.
3. **Confusing Daily vs. Hourly Shapes**: Without hourly resolution, both a scheduled `SELECT *` BigQuery dashboard scan and a weekend retry loop look like a "bad day" on the daily bill.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — 14-Day Spend Monitor)**:
  - *Demo*: Click **1) Static ($1,500)** (Day 8 Monday false-fires, Day 11 Thursday `$1,480` slips under!), then **2) Day-over-Day (>40%)** (noisiest), then **3) Same-Weekday + $200 Floor**.
  - *Observation Check Key*: **A** (*Day 8 Monday false alarm clears cleanly while Day 11 Thursday anomaly lights up crimson*).
- **Step 2 (Predict — The Global %-Only Threshold Trap)**:
  - *Key*: **B** (*Dev alerts loudly for a `$12` spike while Prod silently burns `+$1,200/day` (`$36,000/mo` rate)*).
- **Step 3 (Guided Visual Task — Hourly Incident Fingerprints)**:
  - *Demo*: Cycle through **Retry Loop**, **BigQuery Unpartitioned Scan**, and **Orphaned GPU Pod** so students recognize step-up plateaus vs. periodic query spikes.
  - *Observation Check Key*: **A** (*Isolated periodic vertical spikes every 4 hours tied to scheduled dashboard scans*).
- **Step 4 (Predict — Friday 18:00 Plateau Forensics)**:
  - *Key*: **A** (*Daily emails wait 24–48h for billing export AND a flat hourly plateau means a looping/provisioned resource burning `$8,820`*).
- **Step 5 (Hardening Challenge — Composite Rule & Drill-Down)**:
  - **Part A (Composite Rule Tuning)**: Set `% Threshold` to `≤ 25%` and `Minimum $ Floor` between `$20–$60` (for example `20%` and `$30`). Both `staging-api` (`+$60`, `+25%`) and `prod-bq` (`+$480`, `+30%`) turn emerald `CAUGHT!`, while `dev-sandbox` (`+$12`) and `test-runner` (`+$15`) stay suppressed.
  - **Part B (3-Click Drill-Down)**: `BigQuery (+$465)` → `On-Demand Analysis (+$450)` → `dashboard_v3 (+$430)`.
- **Step 6 (Transfer Check — Closed-Loop Operations)**:
  - *Key*: **B** (*Route composite (`% + $` floor) same-weekday alerts straight to the owning squad Slack channel with a runbook*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **Before Step 1**: *"Raise a hand or type in chat: how many of you have muted an AWS/GCP budget Slack channel because Monday batch jobs kept paging you?"*
- **During Step 5**: *"Why did setting the `$` floor to `$80` fail the challenge even though `prod-bq` fired? Look at `staging-api`: `+$60/day` is a `$1,800/month` leak hiding right under an `$80` floor."*

---

## 5. FOCP Exam Tie-In
- FOCP Anomaly Management questions emphasize **MTTD (Mean Time to Detect)** vs. **MTTR (Mean Time to Resolve)**, **composite `%` + absolute `$` materiality thresholds**, and **automated routing to resource owners** rather than central finance queues.
