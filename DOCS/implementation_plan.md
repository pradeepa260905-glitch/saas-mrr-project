# Implementation Plan — SaaS MRR Analytics & AI-Assisted Anomaly Detection Platform

Architectural roadmap for **CloudFlow Analytics**, an enterprise-grade B2B SaaS revenue intelligence system featuring a production-grade synthetic data generator, T-SQL analytical views, multi-tier Python anomaly detection, Power BI star schema modeling, and AI-assisted root cause analysis.

---

## Technical Stack & Database Requirements

- **Primary Database**: Microsoft SQL Server (T-SQL)
- **Data Engineering & Generator**: Python 3.x, Pandas, NumPy, SciPy, Scikit-learn, PyYAML, Pytest
- **Analytics & Anomaly Engine**: Python (Z-Score, IQR, Rolling Statistics, Isolation Forest)
- **Business Intelligence**: Power BI, Power Query (M), DAX
- **AI Assistance**: Structured LLM context payloads for root-cause narrative generation

---

## Incremental 11-Stage Roadmap

```text
STAGE 1: Business Specification & Data Dictionary
    ↓
STAGE 2: Project Scaffold & YAML Configuration Engine
    ↓
STAGE 3: Customer & Dimension Generator
    ↓
STAGE 4: Subscription Lifecycle Engine
    ↓
STAGE 5: 24-Month Temporal MRR Matrix Generator
    ↓
STAGE 6: Vectorized Revenue Movement Classification
    ↓
STAGE 7: Controlled Anomaly & Ground Truth Injection
    ↓
STAGE 8: Data Validation Engine & Pytest Suite
    ↓
STAGE 9: CSV Export Pipeline
    ↓
STAGE 10: MS SQL Server Import & DDL/DML Scripts
    ↓
STAGE 11: Scalability Review (10k -> 50k+ Customers)
```

---

## Detailed Stage Breakdowns

### STAGE 1: Business Specification & Data Dictionary (Current Stage)
- Define complete entity relationship rules, business parameters, and detailed schema attributes for `CloudFlow Analytics`.
- Formulate precise math formulas for revenue movements ($MRR, ARR, New, Expansion, Contraction, Churn, NRR, ARPU$).
- Create comprehensive Data Dictionary document: `docs/data_dictionary.md` and `docs/business_rules.md`.

### STAGE 2: Project Scaffold & Configuration Engine
- Create workspace directory layout (`config/`, `src/`, `scripts/`, `data/`, `sql/`, `tests/`, `docs/`).
- Create `config/config.yaml` driven by explicit seed, customer count ($N=10,000$), date bounds ($2024-01$ to $2025-12$), pricing tiers, and weighted segment/region distributions.

### STAGE 3: Customer & Dimension Generation (`src/customers.py`, `src/plans.py`)
- Implement deterministic customer generation with behavioral profiles (`Stable`, `Growth`, `High Growth`, `At Risk`, `Churn Prone`, `High Value`).
- Generate plans entity (`Starter`, `Professional`, `Business`, `Enterprise`).

### STAGE 4: Subscription Lifecycle Generation (`src/subscriptions.py`)
- Stateful simulation of start dates, plan assignments, monthly prices, and end dates preventing invalid overlaps.

### STAGE 5: 24-Month MRR Time Series (`src/revenue.py`)
- Generate monthly customer-level state matrix over 24 months ($2024-01$ through $2025-12$) respecting signup dates and churn continuity.

### STAGE 6: Revenue Movement Classification (`src/revenue.py`)
- Vectorized derive logic for `new_mrr`, `expansion_mrr`, `contraction_mrr`, and `churned_mrr` based on $MRR_{t}$ and $MRR_{t-1}$.

### STAGE 7: Controlled Anomaly & Ground Truth Injection (`src/anomalies.py`)
- Inject 10 distinct anomaly patterns (enterprise churn, price hikes, regional outage, mass churn event, billing glitch).
- Generate `anomaly_ground_truth.csv` for downstream precision/recall evaluation.

### STAGE 8: Data Quality & Automated Pytest Suite (`src/validation.py`, `tests/`)
- Validate PK/FK integrity, non-negative values, revenue movement equations, and zero missing customer histories.

### STAGE 9: Production CSV Export Pipeline (`scripts/generate_dataset.py`)
- Export clean CSV files to `data/processed/`.

### STAGE 10: MS SQL Server DDL & Import Pipeline (`sql/`)
- T-SQL DDL scripts (`DATETIME2`, `DECIMAL(18,2)`), Bulk Insert staging, and T-SQL analytical views.

### STAGE 11: Scalability & Performance Benchmarking
- Benchmark 10,000 customers vs 50,000+ customers scalability.

---

## User Confirmation Request

Please confirm if you approve proceeding with **STAGE 1: Business Specification and Data Dictionary**, where we will generate the formal `docs/data_dictionary.md`, `docs/business_rules.md`, and initial data architecture documentation for **CloudFlow Analytics**.
