# Instructor Guide — Lab 09: Cloud Forecasting & Variance

## 1. Session Card
- **Workshop Slot**: `14:05 – 14:35` (**30 minutes** total: `4m` setup · `18m` hands-on · `8m` live debrief — *Tough Topic*)
- **Lab File**: [lab-09-cloud-forecasting-variance.html](../labs/lab-09-cloud-forecasting-variance.html)
- **KodeKloud FOCP Alignment**: Section 6 (*Cloud Forecasting Challenges & Variance Analysis*)
- **Core Mental Model**: *Static annual budgets fail in variable cloud environments; mature Run-grade FinOps teams maintain rolling monthly driver-based forecasts (`Volume × Unit Cost + Launches + Commitments`) within `±12%` and split Volume Variance from Rate/Efficiency Variance.*

---

## 2. Why Students Get Stuck Here
1. **"Over Budget = Bad Engineering"**: Traditional corporate IT treats any `+30%` budget overshoot as a failure, forgetting that `+32%` cloud spend paired with `+35%` revenue user growth actually improves unit margin.
2. **Trend Extrapolation Blindness**: Linear trend lines assume next month grows smoothly at `+$2k/mo`, missing scheduled Q3 feature launches and upcoming Savings Plan commitments.
3. **Mixing Volume & Rate Variance**: Without splitting `+$10k` customer growth from `+$8k` GPU efficiency regression, squads get blamed for customer demand instead of fixing the underlying code drift.

---

## 3. Step-by-Step Live Walkthrough & Answer Key

- **Step 1 (Guided Visual Task — 6-Month Forecast vs. Actuals)**:
  - *Demo*: Click **Flat ($42k/mo)** (`-36.4%` June miss), **Linear Trend (+$2k/mo)** (`-24.2%` June miss), and **Driver-Based (`±2.8%`)**. Point out how May's `+40%` product launch breaks Flat and Trend.
  - *Observation Check Key*: **A** (*Flat (`-36.4%` miss) and Linear Trend (`-24.2%` miss) break at May launch while Driver-Based holds within `±2.8%`*).
- **Step 2 (Predict — Variable Spend Advantage)**:
  - *Key*: **B** (*Verify unit cost (`$/user`) stayed flat—this is healthy revenue scaling, so re-forecast with rolling driver models*).
- **Step 3 (Guided Visual Task — Crawl → Walk → Run Variance Tunnels)**:
  - *Demo*: Click **Crawl (`±20%`)**, **Walk (`±15%`)**, and **Run (`±12%`)** to cement the FOCP accuracy benchmarks.
  - *Observation Check Key*: **A** (*Moving `Crawl → Walk → Run` shrinks the variance band from `±20%` to `±15%` to `±12%` with monthly driver updates*).
- **Step 4 (Predict — Volume vs. Rate Variance Bridge)**:
  - *Key*: **B** (*Separate `+$10k` revenue-backed Volume Variance from `+$8k` GPU Unit-Cost Efficiency Variance to fix the regression*).
- **Step 5 (Hardening Challenge — Q3 Rolling Forecast Builder)**:
  - *Exact 4 Winning Levers*:
    1. **Methodology**: `Driver-Based (Req x Unit)`
    2. **Unit Cost**: `$1.00 / 1k req`
    3. **August Launch**: `Include (+15k/mo Aug-Sep)`
    4. **Q3 Savings Plan Credit**: `Committed (-$10k/mo)`
  - *Result*: `Jul $56,000 (-2.1%)`, `Aug $71,000 (+1.7%)`, `Sep $74,000 (-1.9%)` → Q3 Total **`$201,000`** vs **`$202,400`** actual (`-0.7%`, Run-grade `<= ±12%`).
- **Step 6 (Transfer Check — Monthly Forecast Cadence)**:
  - *Key*: **B** (*Use rolling monthly driver-based forecasts (`Volume x Unit Cost + Launches + SPs`) and split Volume vs Rate variance*).

---

## 4. Virtual Facilitation Prompts (Zoom / Teams Chat)
- **At Step 2**: *"Type in chat: if your SaaS company signed a giant enterprise customer tomorrow and your AWS bill jumped +25%, would your CEO want Engineering to shut down the servers—or re-forecast?"*
- **At Step 5**: *"Why did forgetting the `-$10k/mo` Savings Plan credit break July immediately (`+15.4%` miss)? Because driver forecasts require BOTH usage telemetry AND rate/commitment changes."*

---

## 5. FOCP Exam Tie-In
- Memorize the **Crawl (`±20%`) → Walk (`±15%`) → Run (`±12%`)** forecast accuracy bands, **trend-based vs. driver-based** models, and why cloud forecasting happens on a **rolling cadence** rather than fixed once per year.
