# AWS & GCP Baseline Pricing Models & FinOps Formulas

*Educational baselines (USD, standard US/EU on-demand regions) for consistent
interactive FinOps simulations across all 12 lessons.*

---

## 1. Compute Baselines

| Workload Tier | AWS Example | GCP Example | On-Demand ($/hr) | Monthly (730h) |
| :--- | :--- | :--- | ---: | ---: |
| Micro / Bastion | `t3.micro` (2 vCPU, 1 GB) | `e2-micro` / `e2-small` | `$0.0104` | `$7.59` |
| General x86 | `m6i.large` (2 vCPU, 8 GB) | `n2-standard-2` | `$0.0960` | `$70.08` |
| General ARM/Graviton | `m6g.large` (2 vCPU, 8 GB) | `t2a-standard-2` | `$0.0770` | `$56.21` |
| Compute-Optimized | `c6i.2xlarge` (8 vCPU, 16 GB) | `c2-standard-8` | `$0.3400` | `$248.20` |
| Memory-Optimized | `r6i.large` (2 vCPU, 16 GB) | `n2-highmem-2` | `$0.1260` | `$91.98` |

- **Non-prod schedule savings**: Stopping dev/staging compute nights & weekends
  (e.g., running 50 hrs/wk instead of 168 hrs/wk) cuts compute runtime by **~70%**
  (note: attached block storage still bills 24/7).
- **Commitment Discount Ranges**:
  - **1-yr No-Upfront Compute SP / Flexible CUD**: `~24–28%` off On-Demand
  - **1-yr Instance / Resource CUD**: `~35–40%` off On-Demand
  - **3-yr Compute SP / Flexible CUD**: `~45–50%` off On-Demand
  - **3-yr Instance / Resource CUD**: `~58–63%` off On-Demand
- **Spot / Spot VMs**: `60–85%` off On-Demand (subject to capacity reclamation).

---

## 2. Block & Object Storage Baselines

- **Block Storage**:
  - `gp2` / Standard PD: `$0.10 / GB-month` (IOPS coupled to volume size)
  - `gp3` / Balanced PD: `$0.08 / GB-month` (3,000 baseline IOPS + 125 MB/s included)
  - Unattached EBS/PD & unassociated Elastic/Static IPs (`$0.005/hr = $3.65/mo`): classic zombie waste.
- **Object Storage (S3 / GCS)**:
  - `Standard`: `$0.023 / GB-mo` (GCS Standard `~$0.020 / GB-mo`)
  - `Standard-IA` / `Nearline`: `$0.0125 / GB-mo` (`$0.010` GCS), **30-day minimum storage duration**, **128 KB minimum billable object size** (AWS S3 IA), plus retrieval (`$0.01/GB`) & lifecycle transition fees (`$0.01 / 1,000 requests`).
  - `Glacier Instant Retrieval` / `Coldline`: `~$0.004 / GB-mo`, 90-day minimum, higher retrieval (`$0.03/GB`).
  - `Glacier Deep Archive` / `Archive`: `~$0.00099–$0.0012 / GB-mo`, 180–365-day minimum.
  - **Versioning trap**: Enabling versioning without a `noncurrent_version_expiration` rule retains every overwritten/deleted object version indefinitely at full storage cost.

---

## 3. Networking & Data Transfer

- **Cross-AZ transfer**: `$0.01 / GB` egress + `$0.01 / GB` ingress = `$0.02 / GB` round-trip between AZs.
- **NAT Gateway / Cloud NAT**: `$0.045 / hr` (`$32.85 / mo`) + **`$0.045 / GB`** data processing (double-taxed if routed cross-AZ before hitting NAT!).
- **Internet Egress**: `~$0.09 / GB` (first 10 TB tier); CDN offload (CloudFront / Cloud CDN) typically drops origin egress and caches edge delivery lower.
- **VPC Gateway Endpoint (S3 / DynamoDB) & Private Google Access**: **`$0.00 / GB`** data processing (eliminates NAT Gateway `$0.045/GB` toll for object/DB traffic).
- **VPC Interface Endpoint (PrivateLink)**: `$0.01 / hr` per AZ + `$0.01 / GB` processed.

---

## 4. Databases, Serverless & Analytics

- **DynamoDB**:
  - On-Demand: `$1.25 / million WRUs`, `$0.25 / million RRUs` (handles instant spikes; no throttling from static caps).
  - Provisioned: `~$0.00065 / WCU-hr`, `~$0.00013 / RCU-hr` (cheaper for steady predictable traffic, throttles if burst exceeds provisioned + autoscaling headroom).
- **BigQuery**:
  - On-Demand analysis: **`$6.25 / TiB` scanned** (1 TiB free/mo; unpartitioned `SELECT *` scans full table!).
  - Capacity Editions (Standard/Enterprise): billed per **slot-hour** (e.g., `$0.04–$0.06 / slot-hr` baseline), predictable cap for heavy analytical workloads.
- **Serverless Compute (Lambda / Cloud Run)**:
  - Billed on **GB-seconds** (`memory_GB * duration_sec * ~$0.00001667`) + requests (`$0.20 / million`). Higher memory allocates proportional vCPU, often reducing total duration and total cost.

---

## 5. Kubernetes & GenAI / LLM Baselines

- **Kubernetes**:
  - Pods schedule on `requests`, not actual CPU/RAM usage.
  - **Idle Slack %** = `(Allocated Requests - Actual Usage) / Node Capacity` + unrequested node headroom.
- **GenAI / LLM Token Economics**:
  - Frontier model baseline: `$3.00 / 1M input tokens`, `$15.00 / 1M output tokens`.
  - Small / Mini router model baseline: `$0.15 / 1M input tokens`, `$0.60 / 1M output tokens`.
  - **Prompt caching**: Cached input prefix reads discounted **75–90%** (e.g., `$0.30 / 1M cached input tokens`).

---

## 6. Core FinOps Formulas

- **Coverage %** = `Commitment-Covered Usage Cost / Total Eligible On-Demand-Equivalent Cost`
- **Utilization %** = `Used Commitment / Total Purchased Commitment` *(below 100% indicates wasted unused commitment)*
- **Effective Savings Rate (ESR)** = `1 - (Effective Cost / On-Demand Equivalent Cost)`
- **Unit Cost** = `Total Cloud Cost / Business Metric` *(e.g., $/1,000 API calls, $/order, $/MAU)*

---

## 7. AWS ↔ GCP Terminology Rosetta

| FinOps Concept | AWS Term | GCP Term |
| :--- | :--- | :--- |
| Resource metadata | Cost Allocation Tags | Resource Labels |
| Org grouping | Accounts & OUs | Folders & Projects |
| Raw billing export | Cost & Usage Report (CUR) | BigQuery Cloud Billing Export |
| Native explorer | AWS Cost Explorer | Cloud Billing Reports |
| Flexible commitment | Compute Savings Plan | Spend-based (Flexible) CUD |
| Specific commitment | EC2 Instance SP / Reserved Instance | Resource-based CUD |
| Private storage bypass | VPC Gateway Endpoint | Private Google Access |
| Interruption compute | EC2 Spot Instances | Spot VMs |
