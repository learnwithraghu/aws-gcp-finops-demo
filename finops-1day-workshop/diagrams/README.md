# Cross-Cloud FinOps Pipeline & Consolidation — Draw.io Series

A **5-stage progressive Draw.io architecture series** showing how a cross-cloud FinOps billing, consolidation, allocation, automation, and governance pipeline scales from a simple single-cloud startup setup (**Crawl**) to a global multi-cloud + FinOps Scopes enterprise mesh (**Run**).

Every stage uses the same **5-column left-to-right grid** (`Sources → Export & Gate → FOCUS & Modeling → Analytics & Automation → Personas & Financial Systems`), so when you click through the tabs in a live workshop, your audience watches the pipeline evolve in place.

---

## Quick Open

- **Live Presenting (All 5 Tabs in One Deck)**: Open [`finops-cross-cloud-pipeline-series.drawio`](./finops-cross-cloud-pipeline-series.drawio) in:
  - **VS Code** with the *Draw.io Integration* extension (`hediet.vscode-drawio`),
  - **diagrams.net** (`https://app.diagrams.net` → *File → Open from → Device*), or
  - **Draw.io Desktop**.
- **Individual Stage Files** (for embedding in slides, docs, or single-topic sessions):
  1. [`stage-01-single-cloud-native.drawio`](./stage-01-single-cloud-native.drawio) — *Single-Cloud Native & Siloed Billing*
  2. [`stage-02-cross-cloud-focus-consolidation.drawio`](./stage-02-cross-cloud-focus-consolidation.drawio) — *Cross-Cloud FOCUS Consolidation Lakehouse*
  3. [`stage-03-allocation-amortization-unit-economics.drawio`](./stage-03-allocation-amortization-unit-economics.drawio) — *Allocation, Amortization & Unit Economics*
  4. [`stage-04-automated-governance-finops-as-code.drawio`](./stage-04-automated-governance-finops-as-code.drawio) — *Automated Governance, Anomalies & FinOps-as-Code*
  5. [`stage-05-enterprise-global-scale.drawio`](./stage-05-enterprise-global-scale.drawio) — *Enterprise Global Scale: Multi-Org Mesh, Scopes & ERP*

All official cloud, Kubernetes, data, and workflow SVG icons are embedded offline inside the `.drawio` XML—no internet connection or external icon libraries required.

---

## 5-Stage Scale & Maturity Comparison Matrix

| Stage | Tab Name | FinOps Phase & Maturity | Footprint | Spend Scale | Data Latency | Allocated % | Forecast Variance | Core Bottleneck Solved |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `1. Single-Cloud Native` | Inform · **Crawl** | 1–10 Accts/Projects | `< $50K/mo` | `24–48h` | `~50–65%` | `±20%` | Initial cloud console & budget visibility |
| **2** | `2. Cross-Cloud FOCUS` | Inform · **Crawl → Walk** | 10–50 Accts/Projects | `$50K–$500K/mo` | Daily (`6–24h`) | `75–85%` | `±18%` | Eliminates manual CSVs via canonical **FOCUS 1.0/1.2** schema |
| **3** | `3. Allocation & Unit Econ` | Inform + Optimize · **Walk** | 50–250 Accts/Projects | `$500K–$3M/mo` | Hourly + Daily | `> 88%` (`< 5%` untagged) | `±15%` | Splits shared K8s/platform pools, amortizes SP/CUDs, computes Unit Cost |
| **4** | `4. Automated Governance` | Optimize + Operate · **Walk → Run** | 250–1,000 Accts/Projects | `$3M–$15M/mo` | Near Real-Time + Hourly | `> 92%` | `±12%` | Stops waste pre-deploy (CI/CD) & auto-remediates idle/anomalies |
| **5** | `5. Enterprise Scale` | Full Lifecycle · **Run** | 1,000+ Accts / Multi-Org | `$15M–$200M+/yr` | Multi-Region / Multi-FX | `> 95%` | `±12%` (Driver-Based) | Unifies Cloud + K8s + SaaS + AI/GPU + Carbon into ERP GL & Hub-and-Spoke CoE |

---

## Presenter Walkthrough & Talk Tracks (3–5 Min per Stage)

### Stage 1 — Single-Cloud Native (`Inform · Crawl`)
- **What to highlight**: Point out the **two disconnected horizontal lanes** (AWS vs. GCP). Even with basic tags and GCP labels, Finance still downloads CSVs from two consoles and stitches them in Excel/Sheets at month-end. Call out the **AWS 24h Cost Allocation Tag activation lag** (not retroactive).
- **Key FinOps trap**: Confusing **cash/unblended spikes** (e.g., an upfront Savings Plan purchase) with steady-state monthly product run-rate.
- **Bridge question ("What breaks next?")**: *"What happens when you hit 15–30 accounts/projects across AWS and GCP and the CFO asks: 'What did Product X cost us across both clouds last Tuesday?'"* → **Click to Tab 2**.

### Stage 2 — Cross-Cloud FOCUS Consolidation (`Inform · Crawl → Walk`)
- **What to highlight**: We stop manual CSV exports. **AWS Data Exports (CUR 2.0 Parquet → S3)** and **GCP Detailed Billing + Pricing Export (→ BigQuery)** flow automatically into a **dbt / AWS Glue / Dataform** normalization layer targeting **FOCUS 1.0/1.2**.
- **Key FOCUS callout**: Point to the canonical columns on the schema card (`ProviderName`, `BillingAccountId`, `SubAccountId`, `ListCost`, `ContractedCost`, `BilledCost`, `EffectiveCost`, `UsageQuantity`, `ChargeCategory`, `Tags`). One SQL query now answers AWS + GCP spend together.
- **Bridge question ("What breaks next?")**: *"Your cross-cloud totals work—so why are platform teams arguing about a shared EKS/GKE cluster bill and why did Engineering's spend jump 3x on January 1st when Finance bought a 1-year Savings Plan?"* → **Click to Tab 3**.

### Stage 3 — Allocation, Amortization & Unit Economics (`Inform + Optimize · Walk`)
- **What to highlight**: Two new inputs join the pipeline—**Kubernetes Telemetry (`OpenCost / Kubecost + Prometheus`)** and **CMDB / Business Volume KPIs** (`Orders`, `API Calls`, `Active Customers`). A **Tag & Label Quality Gate** quarantines missing tags (`< 5%` unallocated target).
- **3 Modeling Pillars**:
  1. **Amortization & Rate Engine**: Separates `BilledCost` (Cash) from `EffectiveCost` (Amortized SP/RI/CUD), tracking **ESR**, **Coverage %**, **Utilization %**, **Unused Commitment Waste**, and **Fully Loaded Cost**.
  2. **K8s & Shared Cost Waterfall**: Splits cluster namespaces + idle, then allocates Shared Platform/VPC/Security (`Proportional`, `Even Split`, `Fixed %`).
  3. **Unit Economics & Driver Forecast**: `EffectiveCost ÷ Business Volume` (`$/1k API Calls`, `$/Order`) + driver-based forecast (`±15%` Walk target).
- **Bridge question ("What breaks next?")**: *"Your Looker dashboards are now accurate—but they're still a rearview mirror. If someone merges an unguarded Terraform change or triggers a $5,000 BigQuery scan at 2 AM, when do you find out?"* → **Click to Tab 4**.

### Stage 4 — Automated Governance & FinOps-as-Code (`Optimize + Operate · Walk → Run`)
- **What to highlight**: The pipeline becomes **dual-speed** and **shift-left**.
  - **Left edge (Pre-Deploy)**: `GitHub Actions + Terraform + Infracost + OPA/Kyverno` blocks untagged infra and unexpected PR cost spikes before `terraform apply`.
  - **Event Bus**: `AWS EventBridge + GCP Pub/Sub` streams live anomaly, idle, and CUD/SP drift events alongside the hourly FOCUS Gold Mart.
- **3 Automated Engines**:
  1. **ML Anomaly & Forensics**: Weekday-aware baselines (replacing naive static thresholds) + deployer/SKU/SQL root-cause attribution.
  2. **Auto-Remediation & Guardrails**: `Lambda / Cloud Functions` non-prod parking, zombie EBS/IP cleanup, `gp2 → gp3`, and P95/P99 rightsizing PR bots.
  3. **Commitment Waterline Engine**: Programmatic AWS SP + GCP Flex/Resource CUD portfolio tracking (catching x86 → ARM migrations before locking into 3-year instance-locked RIs).
- **Closed loop**: Alerts hit **Slack**, ROI-ranked actions hit **Jira**, and self-service unit metrics live in **Backstage**.
- **Bridge question ("What breaks next?")**: *"Your AWS and GCP compute is well-governed—so why is your fastest-growing line item now Snowflake, Datadog, and LLM/GPU tokens, while Finance still manually re-keys cloud chargebacks into SAP/NetSuite?"* → **Click to Tab 5**.

### Stage 5 — Enterprise Global Scale (`Full Lifecycle · Run`)
- **What to highlight**: Cloud IaaS/PaaS is only one of **FinOps Foundation's Scopes**. Column 1 unifies **Multi-Org Public Cloud** (multiple AWS/GCP Orgs + EDP private pricing), **Global K8s/GPU fleets**, **SaaS & Data Scopes** (`Snowflake`, `Databricks`, `Datadog`, `MongoDB Atlas` via FOCUS SaaS), and **AI/LLM Token Telemetry + Carbon (`gCO2e`)**.
- **Enterprise Intelligence & Systems**:
  - **Enterprise FOCUS 1.2+ Hub**: Multi-currency FX, EDP discount redistribution, M&A entity mapping (`99.9%` SLA).
  - **Centralized Commitment Treasury** + **AI FinOps Copilot** (natural-language SQL over FOCUS Gold) + **GreenOps (`gCO2e / unit`)**.
  - **Automated ERP / General Ledger Chargeback** (`SAP / NetSuite / Workday` journal entries) and **Hub-and-Spoke CoE** (`Central FinOps CoE` ↔ `Embedded BU Champions` + `CFO/Procurement` + `CTO/Product` + `GreenOps`).

---

## Swap-Out Stack Reference

Every concrete AWS/GCP component in the diagrams is labeled so you can swap in an audience's preferred stack without changing the FinOps architecture pattern:

| Pipeline Layer | Concrete Stack Shown | Common Swap-Out Equivalents |
| :--- | :--- | :--- |
| **Cloud Billing Sources** | AWS CUR 2.0 (S3) + GCP BigQuery Export | Azure Cost Management Exports (EA/MCA), OCI Usage Reports |
| **Cross-Cloud Transfer** | BigQuery Omni / Storage Transfer | S3 ↔ GCS sync, Airbyte, Fivetran, Snowpipe |
| **Transform & Normalization** | dbt / AWS Glue / Dataform | Apache Spark, GCP Dataflow, Databricks Delta Live Tables |
| **Central FinOps Warehouse** | Google BigQuery | AWS Athena + Apache Iceberg, Snowflake, Databricks Lakehouse |
| **Kubernetes Cost Split** | OpenCost / Kubecost + Prometheus | AWS Split Cost Allocation Data, GKE Cost Allocation |
| **BI & Showback** | Looker / Amazon QuickSight | Power BI, Grafana, CloudZero, Vantage, Apptio Cloudability |
| **Shift-Left & Policy** | Terraform + Infracost + OPA / Kyverno | Pulumi, Checkov, AWS Config, GCP Org Policy |
| **Event Bus & Remediation** | EventBridge + Pub/Sub + Lambda / Cloud Functions | Cloud Custodian, AWS Step Functions, Azure Functions |
| **ERP / ITSM** | SAP / NetSuite / Workday + Jira + Backstage | Oracle Fusion, ServiceNow, Linear, MS Teams |

---

## Regenerating & Validating Diagrams

All `.drawio` files are generated deterministically by [`scripts/build_diagrams.py`](./scripts/build_diagrams.py) using the cached official SVG icons in [`scripts/icons_cache.json`](./scripts/icons_cache.json).

```bash
python3 finops-1day-workshop/diagrams/scripts/build_diagrams.py --validate
```

The `--validate` suite verifies valid XML across all 5 standalone files and the 5-tab deck, zero orphan edges, strict parent-child containment, zero non-ancestor overlaps, valid embedded SVGs, and clean edge waypoint routing.
