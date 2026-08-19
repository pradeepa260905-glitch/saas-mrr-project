# SaaS MRR + Anomaly Detection — Project Brief

## 1. Project Goal
Build an AI-assisted SaaS revenue analytics system that automatically tracks Monthly Recurring Revenue (MRR), identifies unusual revenue movements, determines their causes, and presents actionable insights through a Power BI dashboard.

## 2. Business Problem
A SaaS company needs to understand:
- How much MRR was generated?
- Did MRR increase or decrease?
- Which customers generated new revenue?
- Which customers upgraded or downgraded?
- How much MRR was lost through churn?
- Which revenue movements are unusual?
- What caused an anomaly?
- What should management investigate?

The objective is to automate the analytical workflow.

## 3. End-to-End Architecture
Raw Data → SQL Server → Data Cleaning & Validation → MRR Calculation → Python/Pandas EDA → Anomaly Detection → AI-Assisted Root Cause Analysis → Power BI Model → Executive Dashboard → Automated Business Insights

## 4. Dataset
Suggested tables:
- Customers: customer_id, customer_name, industry, country, signup_date, acquisition_channel
- Subscriptions: subscription_id, customer_id, plan_id, start_date, end_date, monthly_price, status
- Plans: plan_id, plan_name, billing_cycle, base_price
- Monthly Revenue: customer_id, month, mrr, new_mrr, expansion_mrr, contraction_mrr, churned_mrr

Target scale: 50,000–200,000+ records.

## 5. Core KPIs
- MRR
- ARR
- New MRR
- Expansion MRR
- Contraction MRR
- Churned MRR
- Net New MRR
- Customer Churn Rate
- Revenue Churn Rate
- ARPU
- Net Revenue Retention
- MoM MRR Growth

## 6. Anomaly Detection
Start with:
- Rolling average
- Rolling standard deviation
- Z-score
- IQR

Advanced option:
- Isolation Forest
- Seasonal anomaly detection
- Forecast-vs-actual analysis

Each anomaly should contain:
Date, Actual MRR, Expected MRR, Variance, Anomaly Score, Severity.

## 7. Root Cause Analysis
Break anomalies down by:
- Customer
- Plan
- Country/region
- Industry
- Acquisition channel
- New MRR
- Expansion MRR
- Contraction MRR
- Churned MRR

## 8. Power BI Dashboard
### Page 1 — Executive Overview
MRR, ARR, MRR Growth, Customer Churn, Revenue Churn, NRR, ARPU, MRR trend, revenue movement, plan and region analysis.

### Page 2 — Revenue Analysis
MRR by month, plan, country, customer, and revenue movement type.

### Page 3 — Anomaly Detection
Actual vs expected MRR, anomaly score, variance, severity, anomaly timeline.

### Page 4 — Customer Investigation
Customer, plan, MRR, MRR change, churn status, revenue contribution, customer history.

## 9. SQL Component
Demonstrate:
- CTEs
- JOINs
- CASE
- LAG/LEAD
- ROW_NUMBER/RANK/DENSE_RANK
- Running totals
- Month-over-month analysis
- Conditional aggregation
- Customer revenue changes
- Query optimization and indexing

## 10. Python Component
Use:
- Pandas
- NumPy
- Matplotlib
- Statistical EDA
- Data-quality checks
- Vectorized transformations
- Rolling statistics
- Z-score/IQR
- Optional Isolation Forest

## 11. AI-Assisted Workflow
Validated analytical output → AI interpretation → human validation → final business insight.

AI can assist with SQL review, Python optimization, DAX assistance, anomaly explanation, documentation, and executive summaries. AI must not invent metrics or unsupported causes.

## 12. Portfolio Deliverables
- SQL scripts
- Python notebooks
- Power BI .pbix
- Data dictionary
- Methodology documentation
- README
- KPI definitions
- Anomaly methodology
- Interview explanation
- Evidence-based resume bullets

## 13. Final Portfolio Positioning
“An AI-Assisted SaaS Revenue Intelligence & Anomaly Detection Platform built using SQL Server, Python, Power BI, DAX, and statistical anomaly detection.”
