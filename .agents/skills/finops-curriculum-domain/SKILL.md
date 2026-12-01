---
name: finops-curriculum-domain
description: >-
  Use when designing or authoring FinOps lessons, cost simulations, billing
  schemas, or AWS and GCP pricing scenarios so terminology, FOCUS fields, and
  unit economics math remain accurate and consistent.
---

# FinOps Curriculum Domain

Ground every interactive FinOps lab in the **FinOps Foundation Framework**
(*Inform → Optimize → Operate*), **FOCUS** (FinOps Open Cost and Usage
Specification), and realistic **AWS & GCP** engineering scenarios for
Cloud/DevOps engineers.

## Core Domain Rules

1. **Framework Anchor**: Tag every lesson with its FinOps Phase (`Inform`,
   `Optimize — Usage`, `Optimize — Rate`, `Quantify & Operate`) and Maturity
   Stage (`Crawl`, `Walk`, `Run`).
2. **FOCUS Billing Terminology**: Use standardized FOCUS column names
   (`ListCost`, `ContractedCost`, `BilledCost`, `EffectiveCost`,
   `UsageQuantity`, `CommitmentDiscountStatus`, `ChargeCategory`) whenever
   showing normalized billing rows or comparing cash vs. amortized spend.
3. **Consistent Pricing Math**: Source all simulated unit rates, commitment
   discounts, storage minimums, transfer tolls, and FinOps formulas (`Coverage %`,
   `Utilization %`, `ESR`, `Unit Cost`) from
   [aws-gcp-pricing-models.md](./references/aws-gcp-pricing-models.md). Never
   invent contradictory prices across lessons.
4. **Cloud-Agnostic Mental Models, Concrete Examples**: Teach the transferable
   FinOps principle first, illustrated with realistic AWS and/or GCP engineering
   examples (HCL, K8s YAML, SQL/BigQuery, IAM/billing exports) where they add
   clarity — without forcing artificial side-by-side toggles on every screen.
5. **Curriculum Alignment**: Follow the 4-chapter, 12-lesson sequence, target
   filenames, and Hardening Challenges defined in
   [curriculum-roadmap.md](./references/curriculum-roadmap.md).
6. **Baseline Disclaimer**: Include a subtle note in every interactive simulator
   stating that unit rates are realistic educational baselines rather than live
   provider quotes.
