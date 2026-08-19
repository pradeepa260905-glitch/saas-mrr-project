# SaaS MRR Analytics & AI-Assisted Anomaly Detection
# Detailed Technical Architecture Document

**Version:** 1.0  
**Status:** Portfolio Project Architecture  
**Primary Database:** Microsoft SQL Server  
**Primary SQL Language:** T-SQL  
**Analytics:** Python  
**BI:** Power BI  
**AI Assistance:** ChatGPT / Claude / Power BI Copilot / Julius AI / NotebookLM

---

# 1. Architecture Overview

The system is an end-to-end SaaS revenue analytics platform designed to transform raw customer and subscription data into validated revenue metrics, detect unusual MRR behavior, investigate root causes, and present actionable insights through Power BI.

## High-Level Flow

```text
                    ┌──────────────────────────┐
                    │       RAW DATA           │
                    │                          │
                    │ CSV / Excel / Synthetic  │
                    │ Customer / Subscription  │
                    │ Plan / Revenue Data      │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │      SQL SERVER          │
                    │                          │
                    │   STAGING DATABASE        │
                    │   Data Quality Checks     │
                    │   Transformation          │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │     ANALYTICAL SQL        │
                    │                          │
                    │ CTEs                     │
                    │ JOINs                    │
                    │ Window Functions         │
                    │ CASE                     │
                    │ Aggregations              │
                    │ Views                    │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │    ANALYTICAL DATA       │
                    │                          │
                    │ Customer MRR             │
                    │ Revenue Movements        │
                    │ Churn / Retention        │
                    │ Monthly Metrics          │
                    └────────────┬─────────────┘
                                 │
                         ┌───────┴────────┐
                         │                │
                         ▼                ▼
              ┌─────────────────┐  ┌──────────────────┐
              │ Python Analytics│  │     Power BI     │
              │                 │  │                  │
              │ Pandas          │  │ Power Query      │
              │ NumPy           │  │ Star Schema      │
              │ SciPy           │  │ DAX              │
              │ Scikit-learn    │  │ Dashboards       │
              └───────┬─────────┘  └────────┬─────────┘
                      │                     │
                      ▼                     │
              ┌─────────────────┐           │
              │ Anomaly Detection│          │
              │                 │           │
              │ Z-Score         │           │
              │ IQR             │           │
              │ Rolling Stats   │           │
              │ Isolation Forest│           │
              └───────┬─────────┘           │
                      │                     │
                      ▼                     │
              ┌─────────────────┐           │
              │ AI-Assisted     │           │
              │ Root-Cause      │───────────┘
              │ Analysis        │
              └───────┬─────────┘
                      │
                      ▼
              ┌─────────────────┐
              │ Business Insight│
              │ & Reporting     │
              └─────────────────┘
```

---

# 2. Technology Stack

## 2.1 Database

**Microsoft SQL Server**

Responsibilities:

- Raw data storage
- Data validation
- Data cleaning
- Business-rule transformations
- MRR calculations
- Revenue movement calculations
- Customer-level analytics
- Aggregation
- Analytical views

## 2.2 SQL

**T-SQL**

Core techniques:

- SELECT
- CASE
- JOIN
- GROUP BY
- HAVING
- CTE
- Window functions
- LAG
- LEAD
- ROW_NUMBER
- RANK
- DENSE_RANK
- SUM OVER
- AVG OVER
- Conditional aggregation
- Date functions
- Temporary tables where appropriate
- Views
- Indexing
- Query optimization

## 2.3 Python

Core libraries:

- Python 3.x
- Pandas
- NumPy
- SciPy
- Scikit-learn
- Matplotlib

Responsibilities:

- Exploratory data analysis
- Statistical analysis
- Data validation
- Feature engineering
- Anomaly detection
- Supporting visualizations

## 2.4 Business Intelligence

**Microsoft Power BI**

Components:

- Power Query
- Semantic model
- Star schema
- DAX
- Time intelligence
- Interactive dashboards
- Drill-through
- Tooltips
- KPI cards

## 2.5 AI Assistance

Potential tools:

- ChatGPT
- Claude
- Power BI Copilot
- Julius AI
- NotebookLM

AI is an assistance layer, not the source of truth.

---

# 3. Architectural Principles

The project follows these principles:

## 3.1 Single Source of Truth

Core business metrics should be based on validated SQL data.

## 3.2 Separation of Layers

Separate:

```text
Raw Data
→ Staging
→ Transformation
→ Analytical Data
→ BI
→ AI Interpretation
```

## 3.3 Reproducibility

Every KPI should be reproducible from source data and documented business logic.

## 3.4 Explainability

Every anomaly should have supporting calculations and traceable contributing factors.

## 3.5 Performance

Queries and transformations should be designed for scalability.

## 3.6 Human Validation

AI-generated interpretations must be validated against actual analytical results.

---

# 4. Data Architecture

The database is divided conceptually into three layers:

```text
                 SQL SERVER
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
     STAGING      CORE DATA    ANALYTICS
```

## Layer 1 — Staging

Contains raw imported data with minimal transformation.

Suggested schema:

```text
stg.Customers
stg.Subscriptions
stg.Plans
stg.MonthlyRevenue
```

Purpose:

- Preserve source structure
- Perform initial validation
- Detect duplicates
- Detect missing values
- Validate data types

---

# 5. Core Data Layer

The core layer contains cleaned entities.

Suggested schema:

```text
dbo.Customers
dbo.Subscriptions
dbo.Plans
dbo.DateDimension
```

Relationships:

```text
Customers
    │
    └────< Subscriptions
              │
              └────> Plans
```

---

# 6. Analytical Data Layer

The analytical layer contains business-ready datasets.

Suggested objects:

```text
analytics.vw_CustomerMRR
analytics.vw_MonthlyMRR
analytics.vw_RevenueMovements
analytics.vw_CustomerChurn
analytics.vw_MRRAnomalies
analytics.vw_CustomerRevenueContribution
```

These views can feed Power BI and Python workflows.

---

# 7. Database Schema

## 7.1 Customers

```text
Customers
---------
customer_id       PK
customer_name
industry
country
signup_date
acquisition_channel
created_at
```

## 7.2 Plans

```text
Plans
-----
plan_id           PK
plan_name
billing_cycle
base_price
plan_category
```

## 7.3 Subscriptions

```text
Subscriptions
-------------
subscription_id   PK
customer_id       FK
plan_id           FK
start_date
end_date
monthly_price
status
created_at
```

## 7.4 Monthly Revenue

```text
MonthlyRevenue
--------------
revenue_id        PK
customer_id       FK
month
mrr
new_mrr
expansion_mrr
contraction_mrr
churned_mrr
```

---

# 8. Data Relationships

```text
                    DimCustomer
                         │
                         │ 1:M
                         ▼
DimDate ───────────> FactMRR <────────── DimPlan
                         ▲
                         │
                         │
                    DimRegion
```

For Power BI, use a star schema rather than a single large denormalized table.

---

# 9. Data Ingestion Architecture

Initial portfolio implementation:

```text
CSV / Excel
    │
    ▼
SQL Server Import
    │
    ▼
Staging Tables
    │
    ▼
Validation
    │
    ├── Valid ──────> Core Tables
    │
    └── Invalid ────> Data Quality Log
```

Future production enhancement:

```text
Source System
     ↓
Automated ETL
     ↓
SQL Server Staging
     ↓
Validation
     ↓
Core
     ↓
Analytics
```

---

# 10. Data Quality Architecture

Data quality checks should include:

## Completeness

- Missing customer IDs
- Missing subscription IDs
- Missing dates
- Missing MRR

## Validity

- Negative MRR
- Invalid dates
- Invalid status values
- Invalid plan references

## Uniqueness

- Duplicate customers
- Duplicate subscriptions
- Duplicate monthly revenue records

## Referential Integrity

Verify:

```text
Subscription.customer_id
→ Customers.customer_id
```

and:

```text
Subscription.plan_id
→ Plans.plan_id
```

## Consistency

Check that:

```text
MRR ≈ New + Expansion - Contraction - Churn
```

where appropriate according to the project's exact business definitions.

---

# 11. MRR Calculation Architecture

MRR is the central metric.

Conceptual calculation:

```text
Active Subscription
        │
        ▼
Monthly Recurring Value
        │
        ▼
Customer MRR
        │
        ▼
Monthly Company MRR
```

Monthly MRR should be available at:

- Customer
- Plan
- Country
- Industry
- Acquisition channel
- Company

---

# 12. Revenue Movement Architecture

For each customer, compare current and previous MRR.

```text
Current MRR
     │
     ▼
Previous MRR
     │
     ▼
Compare
     │
     ├── Previous = 0, Current > 0
     │        → New MRR
     │
     ├── Current > Previous
     │        → Expansion
     │
     ├── Current < Previous, Current > 0
     │        → Contraction
     │
     └── Current = 0, Previous > 0
              → Churn
```

This classification should be implemented carefully in T-SQL and validated against sample customers.

---

# 13. Advanced SQL Architecture

The project should intentionally demonstrate advanced T-SQL.

## Example Analytical Flow

```text
Base Data
   ↓
CTE: Monthly Customer MRR
   ↓
CTE: Previous Month MRR
   ↓
Window Function: LAG()
   ↓
CTE: Revenue Movement
   ↓
Aggregation
   ↓
Analytical View
```

## Key Window Functions

```sql
LAG()
LEAD()
ROW_NUMBER()
RANK()
DENSE_RANK()
SUM() OVER()
AVG() OVER()
```

Use cases:

- Previous-month MRR
- Customer ranking
- Running revenue
- Rolling average
- Top customers by segment
- Revenue contribution

---

# 14. SQL Performance Architecture

Performance should be evaluated using:

- Actual execution plan
- Logical reads
- CPU time
- Elapsed time
- Estimated vs actual rows

Optimization techniques:

```text
Avoid SELECT *
        ↓
Filter appropriately
        ↓
Index join/filter columns
        ↓
Use SARGable predicates
        ↓
Avoid unnecessary joins
        ↓
Review execution plan
```

Potential indexes:

```text
Customers(customer_id)
Subscriptions(customer_id)
Subscriptions(plan_id)
MonthlyRevenue(customer_id, month)
MonthlyRevenue(month)
```

Indexes must be tested against the actual workload rather than added blindly.

---

# 15. Python Architecture

Python consumes validated analytical data.

```text
SQL Server
    ↓
SQL Query / View
    ↓
Python
    ↓
Pandas DataFrame
    ↓
Data Validation
    ↓
EDA
    ↓
Feature Engineering
    ↓
Anomaly Detection
    ↓
Output Dataset
```

---

# 16. Python Data Processing

Recommended workflow:

```text
Load
 ↓
Inspect
 ↓
Validate
 ↓
Clean
 ↓
Transform
 ↓
Analyze
 ↓
Detect anomalies
 ↓
Export results
```

Use vectorized operations whenever practical.

Preferred:

```python
df["mrr_change"] = df["mrr"] - df["previous_mrr"]
```

Avoid unnecessary row-by-row loops.

---

# 17. Statistical EDA Architecture

Analyze:

## Distribution

- Mean
- Median
- Standard deviation
- Percentiles

## Time Series

- Monthly MRR
- Growth
- Volatility
- Rolling statistics

## Customer Behavior

- Revenue distribution
- Customer concentration
- Churn patterns
- Plan-level performance

## Relationships

- Correlation
- Segment comparisons
- Revenue-driver analysis

---

# 18. Anomaly Detection Architecture

Use a layered approach.

## Level 1 — Rolling Statistics

```text
Actual MRR
     │
     ▼
Rolling Mean
     │
     ▼
Rolling Standard Deviation
     │
     ▼
Expected Range
```

## Level 2 — Z-Score

```text
Z = (X - μ) / σ
```

Large absolute values indicate unusual observations.

## Level 3 — IQR

```text
IQR = Q3 - Q1

Lower Bound = Q1 - 1.5 × IQR
Upper Bound = Q3 + 1.5 × IQR
```

## Level 4 — Optional ML

Isolation Forest can be used for more advanced multivariate anomaly detection.

---

# 19. Anomaly Output Schema

Recommended output:

```text
anomaly_id
month
actual_mrr
expected_mrr
variance
variance_pct
z_score
anomaly_method
severity
affected_customers
affected_plan
affected_region
primary_driver
validation_status
```

---

# 20. Anomaly Investigation Architecture

```text
              MRR Anomaly
                   │
                   ▼
           Revenue Movement
                   │
        ┌──────────┼───────────┐
        ▼          ▼           ▼
      Churn    Contraction  Expansion
        │
        ▼
      Customer
        │
        ▼
       Plan
        │
        ▼
      Region
        │
        ▼
    Root Cause
```

---

# 21. Power BI Architecture

Power BI should connect primarily to validated analytical SQL objects.

```text
SQL Server
    ↓
Analytical Views
    ↓
Power Query
    ↓
Semantic Model
    ↓
DAX Measures
    ↓
Reports
```

Avoid placing complex business logic randomly across Power Query, calculated columns, SQL, and DAX.

Define a clear ownership strategy:

```text
SQL:
Data preparation + reusable analytical datasets

Power Query:
BI-specific transformations

DAX:
Measures and semantic calculations

Python:
Statistical analysis + anomaly detection
```

---

# 22. Power BI Star Schema

```text
                         DimCustomer
                              │
                              │
                              ▼
DimDate ───────────────> FactMRR <────────────── DimPlan
                              ▲
                              │
                              │
                         DimRegion
```

## Fact Table

`FactMRR`

Potential columns:

```text
date_key
customer_key
plan_key
region_key
mrr
new_mrr
expansion_mrr
contraction_mrr
churned_mrr
```

## Dimension Tables

```text
DimDate
DimCustomer
DimPlan
DimRegion
```

---

# 23. DAX Architecture

Create reusable measures instead of duplicating calculations.

Core measures:

```text
Total MRR
Previous MRR
MRR Growth
MRR Growth %
New MRR
Expansion MRR
Contraction MRR
Churned MRR
ARR
ARPU
Customer Churn %
Revenue Churn %
NRR %
```

Advanced DAX concepts:

- CALCULATE
- FILTER
- REMOVEFILTERS
- ALL
- VALUES
- SELECTEDVALUE
- SUMX
- AVERAGEX
- RANKX
- DIVIDE
- SWITCH
- Time intelligence

---

# 24. Dashboard Architecture

## Page 1 — Executive Overview

```text
┌─────────┬─────────┬─────────┬─────────┐
│   MRR   │   ARR   │ Growth  │   NRR   │
└─────────┴─────────┴─────────┴─────────┘

              MRR Trend

     Revenue Movement Waterfall

       Plan        Region
```

Purpose:

Give executives an immediate understanding of revenue health.

---

## Page 2 — Revenue Analysis

Focus:

- MRR trend
- New MRR
- Expansion
- Contraction
- Churn
- Plan performance
- Regional performance
- Customer concentration

---

## Page 3 — Anomaly Detection

```text
Actual MRR
Expected MRR
Anomaly Score
Severity
Variance
```

Include drill-through to contributing revenue drivers.

---

## Page 4 — Customer Investigation

Provide:

- Customer profile
- MRR history
- Revenue movement
- Plan
- Region
- Churn status
- Revenue contribution

---

# 25. AI Architecture

AI sits after validated analytics.

```text
Validated SQL Metrics
        ↓
Python Anomaly Results
        ↓
Structured Insight Payload
        ↓
AI
        ↓
Business Explanation
        ↓
Human Validation
        ↓
Final Insight
```

AI input should be structured.

Example:

```text
Metric: MRR
Current Month: July
Current MRR: 381000
Previous MRR: 449000
Change: -15.1%
Churned MRR: 22000
Contraction MRR: 14000
Top Plan Impact: Enterprise
Top Region Impact: North America
```

AI should explain these facts without creating unsupported conclusions.

---

# 26. AI Tool Responsibilities

## ChatGPT / Claude

Use for:

- SQL review
- Python code review
- DAX assistance
- Documentation
- Insight drafting
- Interview preparation

## Power BI Copilot

Use for:

- Report exploration
- Natural-language analysis
- DAX/report assistance where available

## Julius AI

Use for:

- Rapid EDA
- Statistical exploration
- Visualization exploration

## NotebookLM

Use as the project's documentation/knowledge layer:

```text
PRD
Project Brief
Data Dictionary
Metric Definitions
SQL Documentation
Analysis Notes
Business Requirements
```

---

# 27. AI Validation Layer

Never use this flow:

```text
Raw Data → AI → Business Decision
```

Use:

```text
Raw Data
   ↓
SQL Validation
   ↓
Python Analysis
   ↓
Anomaly Detection
   ↓
AI Explanation
   ↓
Analyst Validation
   ↓
Business Decision
```

---

# 28. Data Lineage

Every major KPI should have a traceable path.

Example:

```text
Raw Subscription Data
        ↓
stg.Subscriptions
        ↓
Core Subscription Data
        ↓
Customer Monthly MRR
        ↓
FactMRR
        ↓
DAX [Total MRR]
        ↓
Power BI MRR KPI
```

For an anomaly:

```text
Raw Revenue
    ↓
SQL MRR
    ↓
Python Rolling Analysis
    ↓
Anomaly Score
    ↓
Power BI Anomaly Table
    ↓
AI Explanation
```

---

# 29. Security and Privacy

For a portfolio project:

- Use synthetic or anonymized customer data.
- Do not expose real customer information.
- Do not place credentials in GitHub.
- Use environment variables for database credentials.
- Do not commit `.env` files.
- Do not commit database passwords.
- Keep AI prompts free of sensitive information.

---

# 30. Project Repository Architecture

Recommended GitHub structure:

```text
SaaS-MRR-Anomaly-Detection/
│
├── README.md
│
├── docs/
│   ├── project-brief.md
│   ├── prd.md
│   ├── architecture.md
│   ├── data-dictionary.md
│   ├── metric-definitions.md
│   └── methodology.md
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── sample/
│
├── sql/
│   ├── 01_schema/
│   ├── 02_staging/
│   ├── 03_cleaning/
│   ├── 04_mrr/
│   ├── 05_revenue_movements/
│   ├── 06_anomaly_analysis/
│   └── 07_indexes/
│
├── python/
│   ├── 01_data_validation.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_mrr_analysis.ipynb
│   └── 04_anomaly_detection.ipynb
│
├── powerbi/
│   └── SaaS_MRR_Analytics.pbix
│
└── screenshots/
    ├── executive_overview.png
    ├── revenue_analysis.png
    ├── anomaly_detection.png
    └── customer_investigation.png
```

---

# 31. Development Phases

## Phase 1 — Requirements

Deliverables:

- PRD
- Project brief
- Architecture
- Data dictionary
- KPI definitions

---

## Phase 2 — Data

Tasks:

- Obtain/create synthetic SaaS data.
- Validate business rules.
- Load into SQL Server.
- Create staging tables.

---

## Phase 3 — SQL

Tasks:

- Create schemas.
- Create tables.
- Load data.
- Add constraints.
- Clean data.
- Build MRR calculations.
- Build revenue movement logic.
- Build analytical views.
- Optimize queries.

---

## Phase 4 — Python

Tasks:

- Connect to SQL Server.
- Extract analytical data.
- Perform EDA.
- Calculate statistical features.
- Detect anomalies.
- Validate anomaly results.
- Export anomaly dataset.

---

## Phase 5 — Power BI

Tasks:

- Connect to SQL Server.
- Configure Power Query.
- Build star schema.
- Create DAX measures.
- Build four dashboard pages.
- Add drill-through.
- Add tooltips.
- Validate KPIs.

---

## Phase 6 — AI

Tasks:

- Prepare structured anomaly summaries.
- Create AI prompts.
- Generate explanations.
- Validate AI output.
- Document AI workflow.

---

## Phase 7 — Optimization

Tasks:

- Review SQL execution plans.
- Measure query performance.
- Optimize indexes.
- Optimize Python transformations.
- Optimize DAX.
- Reduce Power BI model complexity.

---

## Phase 8 — Portfolio

Tasks:

- Create GitHub repository.
- Write README.
- Add architecture diagram.
- Add screenshots.
- Document methodology.
- Document business insights.
- Prepare interview explanation.
- Create evidence-based resume bullets.

---

# 32. Monitoring and Validation

Before finalizing the project, validate:

## SQL

- Row counts
- Duplicate counts
- Null counts
- Revenue totals
- MRR reconciliation

## Python

- Anomaly counts
- Statistical thresholds
- False positives
- Data distributions

## Power BI

- KPI reconciliation with SQL
- Filter behavior
- Date calculations
- Drill-through behavior

## AI

- Factual accuracy
- No unsupported claims
- Correct metric references
- Clear distinction between evidence and interpretation

---

# 33. Testing Strategy

## Unit-Level Tests

Validate individual SQL calculations and Python functions.

## Data Tests

Validate:

```text
Primary keys
Foreign keys
Nulls
Duplicates
Date ranges
Revenue values
```

## KPI Reconciliation

Compare:

```text
SQL MRR
     =
Python MRR
     =
Power BI MRR
```

Small differences must be investigated, not ignored.

## Dashboard Testing

Test:

- Date filters
- Customer filters
- Plan filters
- Region filters
- Drill-through
- KPI consistency

---

# 34. Performance Targets

These are project targets, not guaranteed production SLAs.

Suggested targets:

| Component | Target |
|---|---|
| SQL analytical query | < 5 seconds for portfolio dataset |
| Python processing | < 30 seconds for normal monthly run |
| Power BI interaction | Responsive under normal filtering |
| Data refresh | < 2 minutes for portfolio dataset |
| KPI reconciliation | 100% agreement after validation |

Record actual measurements in the project documentation.

---

# 35. Definition of Done

The architecture is successfully implemented when:

- [ ] SQL Server database is created.
- [ ] Staging layer exists.
- [ ] Core layer exists.
- [ ] Analytical layer exists.
- [ ] Data-quality checks are implemented.
- [ ] MRR is validated.
- [ ] Revenue movements are validated.
- [ ] Advanced T-SQL is demonstrated.
- [ ] SQL performance is evaluated.
- [ ] Python EDA is complete.
- [ ] Anomaly detection is implemented.
- [ ] Anomaly results are validated.
- [ ] Power BI star schema is implemented.
- [ ] DAX measures are validated.
- [ ] Four dashboard pages are completed.
- [ ] Drill-through works.
- [ ] AI-assisted explanation workflow is implemented.
- [ ] AI outputs are validated.
- [ ] Data lineage is documented.
- [ ] GitHub repository is organized.
- [ ] README is complete.
- [ ] Interview explanation is prepared.
- [ ] Resume metrics are evidence-based.

---

# 36. Final Architecture Summary

```text
┌─────────────────────────────────────────────────────────────┐
│                     SAAS DATA SOURCES                       │
│              CSV / Excel / Synthetic Data                  │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                     MS SQL SERVER                           │
│                                                             │
│  STAGING → CORE → ANALYTICAL                                │
│                                                             │
│  T-SQL | CTEs | Window Functions | Views | Indexes          │
└────────────────────────────┬────────────────────────────────┘
                             │
                 ┌───────────┴───────────┐
                 │                       │
                 ▼                       ▼
┌───────────────────────────┐  ┌──────────────────────────────┐
│       PYTHON LAYER        │  │        POWER BI LAYER        │
│                           │  │                              │
│ Pandas                    │  │ Power Query                  │
│ NumPy                     │  │ Star Schema                  │
│ SciPy                     │  │ DAX                          │
│ Scikit-learn              │  │ Interactive Reports          │
└─────────────┬─────────────┘  └──────────────┬───────────────┘
              │                               │
              ▼                               │
┌───────────────────────────┐                  │
│   ANOMALY DETECTION       │                  │
│                           │                  │
│ Rolling Statistics        │                  │
│ Z-Score                   │                  │
│ IQR                       │                  │
│ Isolation Forest          │                  │
└─────────────┬─────────────┘                  │
              │                               │
              ▼                               │
┌───────────────────────────┐                  │
│    AI ASSISTANCE LAYER    │◄─────────────────┘
│                           │
│ ChatGPT / Claude          │
│ Power BI Copilot          │
│ Julius AI / NotebookLM   │
└─────────────┬─────────────┘
              │
              ▼
┌─────────────────────────────────────────────────────────────┐
│                 VALIDATED BUSINESS INSIGHTS                 │
│                                                             │
│ "What changed?" → "Why?" → "Where?" → "What should we do?"│
└─────────────────────────────────────────────────────────────┘
```

## Final Technology Stack

**Database:** Microsoft SQL Server  
**SQL:** T-SQL  
**Programming:** Python  
**Data Processing:** Pandas, NumPy  
**Statistics:** SciPy  
**Machine Learning:** Scikit-learn  
**BI:** Power BI  
**ETL:** Power Query  
**Analytics:** DAX  
**Anomaly Detection:** Statistical methods + optional Isolation Forest  
**AI Assistance:** ChatGPT / Claude / Power BI Copilot / Julius AI / NotebookLM  
**Version Control:** Git / GitHub

## Portfolio Positioning

> **Built an end-to-end AI-assisted SaaS Revenue Intelligence and Anomaly Detection platform using Microsoft SQL Server, T-SQL, Python, statistical analysis, Power BI, and DAX to automate MRR analysis, detect unusual revenue movements, investigate root causes, and deliver validated business insights.**
