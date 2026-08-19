# CloudFlow Analytics — SaaS MRR & AI Anomaly Detection Platform

An enterprise-grade B2B SaaS revenue intelligence platform that generates a realistic synthetic subscription dataset, performs T-SQL analytics in Microsoft SQL Server, executes multi-tier Python anomaly detection, models a Power BI star schema, and delivers AI-assisted root-cause explanations.

---

## Architecture Flow

```text
Synthetic Generator (Python)
    ↓ CSV Export
MS SQL Server (Staging -> Core -> Analytical Views)
    ↓
Python EDA & Anomaly Engine (Z-Score, IQR, Isolation Forest)
    ↓
Power BI Semantic Model (Star Schema + DAX Measures)
    ↓
AI Root Cause Assistance (Structured Payload + Validated Narrative)
```

---

## Project Directory Structure

```text
saas-mrr-project/
├── config/
│   └── config.yaml             # Generator YAML parameters (seed, plans, segments, anomalies)
├── src/                        # Modular Python generator package
│   ├── generator.py            # Main SaaSDataGenerator class
│   ├── customers.py            # Customer demographic & behavioral profile generator
│   ├── plans.py                # Plan tier definitions generator
│   ├── subscriptions.py        # Subscription lifecycle engine
│   ├── revenue.py              # 24-month MRR & revenue movement classifier
│   ├── anomalies.py            # Controlled anomaly injector & ground truth generator
│   ├── validation.py           # Automated data quality audit engine
│   └── utils.py                # Configuration loader, logging & seed utilities
├── scripts/
│   └── generate_dataset.py     # CLI execution script
├── tests/                      # Pytest suite
│   ├── conftest.py             # Fixtures
│   └── test_config.py          # Config & generator unit tests
├── docs/                       # Project documentation & specs
│   ├── business-rules.md       # SaaS business logic & reconciliation identities
│   ├── data-dictionary.md      # T-SQL table schemas
│   └── anomaly-methodology.md  # 10 injected anomaly patterns & severity matrix
├── DOCS/                       # Context & Stage Completion Reports
│   └── stage_completion_reports/
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git exclude patterns
└── README.md                   # Project overview & guide
```

---

## Quick Start

### 1. Installation
```bash
pip install -r requirements.txt
```

### 2. Configuration & Test Generation
To verify configuration and generator startup:
```bash
python scripts/generate_dataset.py --config config/config.yaml --seed 42
```

### 3. Run Pytest Suite
```bash
pytest
```
