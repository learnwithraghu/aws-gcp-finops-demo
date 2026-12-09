# Instructor Guide — Lab 02: Tags, Labels & Activation Lag

## 1. Session Card
- **Workshop Slot**: `09:40 – 10:00` (**20 minutes** total: `2m` setup · `12m` hands-on · `6m` live debrief)
- **Lab File**: [lab-02-tagging-labels-activation-lag.html](../labs/lab-02-tagging-labels-activation-lag.html)
- **KodeKloud FOCP Alignment**: Section 4 (*Cloud Cost Management — AWS & GCP Demos*) & *Inform — Allocation*
- **Core Mental Model**: *Tag/label hygiene makes direct costs visible, but structural account/project boundaries and Day-0 tag activation prevent unbackfillable blind spots.*

---

## 2. Why Students Get Stuck Here
1. **"We Tagged Everything Yesterday — Why Is Last Week Still Unallocated?"**: Most engineers assume activating an AWS Cost Allocation Tag backfills historical billing exports. Step 2 nails down that activation is strictly **forward-only**.
2. **AWS Tags vs. GCP Labels Confusion**: Students often treat AWS tags and GCP labels as identical, forgetting AWS key case sensitivity (`team` ≠ `Team`) and GCP's strict lowercase/hyphen character constraints.
3. **Untaggable Cloud Costs**: Even 100% tag compliance misses internet egress, cross-AZ transfer, and support charges inside a shared account unless isolated via AWS Accounts/OUs or GCP Projects/Folders.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — Drain Unallocated Pillar)**:
  - *Demo*: Tag `checkout-rds`, `search-redis`, and `data-kafka` and highlight how `data-platform` jumps past `search` once Kafka (`$1,700`) is attributed.
  - *Observation Check Key*: **A** (*`checkout` leads at `$5,300/mo`, followed by `data-platform` at `$3,750/mo` and `search` at `$2,950/mo`*).
- **Step 2 (Predict — Tag Activation Lag)**:
  - *Key*: **B** (*Only Days 18–30 show the tag in reports while Days 1–17 stay unallocated*).
- **Step 3 (Guided Visual Task — Flat Account vs. Org Hierarchy)**:
  - *Demo*: Toggle **Flat Shared Account** → **Account / GCP Project Hierarchy** and point to the middle `$1,450` untaggable fees pillar turning emerald.
  - *Observation Check Key*: **A** (*Dedicated projects or accounts catch `$1,450` of untaggable egress and snapshot fees automatically*).
- **Step 4 (Predict — Case Sensitivity & GCP Labels)**:
  - *Key*: **B** (*AWS treats `team` and `Team` as separate keys, leaving S3 unallocated under `team`*).
- **Step 5 (Hardening Challenge — Multi-Cloud HCL Blocks)**:
  - `aws_s3_bucket.search_index.tags` → `{ team = "search" }`
  - `aws_dynamodb_table.orders.tags` → `{ team = "checkout" }`
  - `aws_nat_gateway.edge.tags` → `{ team = "checkout" }`
  - `google_compute_instance.ml_worker.labels` → `{ team = "data-platform" }`
  - *Result*: `Unallocated = 0.0%`, `Schema Errors = 0`.
- **Step 6 (Transfer Check — Preventing Drift)**:
  - *Key*: **A** (*Configure Terraform `default_tags` plus CI policy checks alongside team-scoped AWS accounts or GCP projects*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **Before Step 2 (Poll)**: *"Type in chat: If I turn on a Cost Allocation Tag in AWS Billing today on December 18, do my December 1–17 costs retroactively update? Yes or No?"*
- **During Step 5 Debrief**: *"Notice that `ml_worker` wasn't just missing a tag—it failed GCP's label syntax because of uppercase letters and a space. Always lint labels in CI before `terraform apply`."*

---

## 5. FOCP Exam Tie-In
- Tests **Allocation** capability (`Inform` phase): tags vs. labels, account/project structures, why 100% tagging is rarely realistic without structural hierarchy, and Crawl (`50%`) → Walk (`80%`) → Run (`90%+`) allocation benchmarks.
