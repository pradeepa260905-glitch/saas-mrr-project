# PRD — SaaS MRR Analytics & AI-Assisted Anomaly Detection Platform

## 1. Product Overview
**Product Name:** SaaS MRR Analytics & AI-Assisted Anomaly Detection Platform  
**Product Type:** Data Analytics & Business Intelligence Platform  
**Target Users:** SaaS founders, finance teams, revenue operations teams, sales leaders, customer success teams, and data analysts.

**Primary Technologies:** Microsoft SQL Server, Python/Pandas/NumPy, Power BI, DAX, Power Query, statistical anomaly detection, AI-assisted analysis.

## 2. Executive Summary
The platform transforms raw customer and subscription data into actionable business intelligence through data ingestion, SQL transformation, MRR calculation, Python analysis, anomaly detection, AI-assisted explanation, and Power BI visualization.

The objective is to reduce manual revenue analysis and help management understand what changed, why it changed, and where action is required.

## 3. Problem Statement
SaaS businesses need reliable answers about MRR changes, churn, expansion, contraction, unusual revenue patterns, and their root causes. Manual spreadsheet-based analysis is time-consuming and can delay detection of revenue problems.

## 4. Product Goal
The platform shall:
1. Monitor recurring revenue.
2. Track MRR and ARR.
3. Analyze customer revenue movements.
4. Measure churn and retention.
5. Detect unusual MRR behavior.
6. Investigate anomaly drivers.
7. Generate AI-assisted business explanations.
8. Present insights through Power BI.

## 5. Success Criteria
Users can:
- View current and historical MRR.
- Understand MoM MRR changes.
- Identify new, expansion, contraction, and churned MRR.
- Identify customers responsible for revenue movements.
- Automatically flag statistically unusual revenue periods.
- Drill from anomalies to contributing customers/plans/regions.
- View validated business insights.
- Reduce repetitive manual analysis.

## 6. Target Users
### SaaS Founder / Executive
Needs high-level KPIs, growth trends, warning signals, and concise explanations.

### Finance / Revenue Analyst
Needs accurate MRR calculations, revenue movement analysis, and customer-level investigation.

### Customer Success Manager
Needs churn information, at-risk customers, revenue contribution, and expansion opportunities.

### Data Analyst
Needs clean analytical data, SQL transformations, Python analysis, Power BI modeling, and anomaly outputs.

## 7. Scope
### In Scope
- Customer, subscription, plan, and revenue data.
- MRR, ARR, new/expansion/contraction/churned MRR.
- Customer churn, revenue churn, ARPU, NRR, MoM growth.
- Statistical anomaly detection.
- Root-cause analysis.
- Power BI dashboards.
- AI-assisted insight generation.

### Out of Scope for MVP
- Payment processing.
- Direct CRM modification.
- Automatic customer communication.
- Autonomous financial decisions.
- Production-grade ML forecasting.
- Automated pricing decisions.

## 8. High-Level Architecture
Raw Data → SQL Server → Analytical Layer → Python EDA/Anomaly Detection → AI Explanation → Power BI → Executive Dashboard.

## 9. Data Requirements
### Customer
customer_id, customer_name, industry, country, signup_date, acquisition_channel

### Subscription
subscription_id, customer_id, plan_id, start_date, end_date, monthly_price, status

### Plan
plan_id, plan_name, billing_cycle, base_price

### Monthly Revenue
customer_id, month, mrr, new_mrr, expansion_mrr, contraction_mrr, churned_mrr

## 10. Core Business Definitions
### MRR
Sum of active customer recurring revenue.

### ARR
MRR × 12.

### Net New MRR
New MRR + Expansion MRR − Contraction MRR − Churned MRR.

### MRR Growth
(Current MRR − Previous MRR) / Previous MRR × 100.

### Customer Churn Rate
Customers Churned / Customers at Beginning of Period × 100.

### Revenue Churn Rate
Churned MRR / Beginning MRR × 100.

### ARPU
MRR / Active Customers.

### Net Revenue Retention
(Beginning MRR + Expansion MRR − Contraction MRR − Churned MRR) / Beginning MRR × 100.

## 11. Functional Requirements
### FR-01 — Data Ingestion
Accept customer, subscription, plan, and revenue data. Validate required columns and identify duplicates.

### FR-02 — Data Cleaning
Flag missing customer IDs, duplicate subscriptions, invalid dates, invalid revenue values, missing plans, and inconsistent status values.

### FR-03 — MRR Calculation
Calculate MRR at customer, plan, region/country, and company levels.

### FR-04 — Revenue Movement
Classify changes as new, expansion, contraction, or churned MRR.

### FR-05 — Customer Analysis
Identify highest-MRR customers, fastest-growing customers, declining customers, recently churned customers, and repeated contractions.

### FR-06 — Anomaly Detection
Automatically identify unusual MRR movements using rolling statistics, Z-score, and IQR in the MVP. Advanced options include Isolation Forest and seasonal methods.

Each anomaly must contain date, actual MRR, expected MRR, variance, anomaly score, and severity.

## 12. Anomaly Severity
- **Normal:** Small deviation.
- **Warning:** Moderate deviation requiring investigation.
- **Critical:** Large deviation potentially material to revenue.

Thresholds should ultimately be based on historical business behavior.

## 13. Root Cause Analysis
Break anomalies down by customer, plan, region, industry, acquisition channel, new MRR, expansion MRR, contraction MRR, and churned MRR.

## 14. AI-Assisted Insight Generation
AI receives validated analytical outputs and produces concise explanations. The system must distinguish observed facts, calculated metrics, and AI-generated interpretation.

AI must not invent metrics, invent causes, modify source data without validation, or make autonomous financial decisions.

## 15. Power BI Requirements
### Dashboard 1 — Executive Overview
MRR, ARR, MRR Growth, Customer Churn, Revenue Churn, NRR, ARPU, MRR trend, revenue movement, plan and region analysis.

### Dashboard 2 — Revenue Analysis
MRR by month, plan, country, customer, and movement type.

### Dashboard 3 — Anomaly Detection
Actual MRR, expected MRR, anomaly score, variance, severity, and anomaly timeline.

### Dashboard 4 — Customer Investigation
Customer, plan, MRR, MRR change, churn status, revenue contribution, and history.

## 16. Data Model
Use a Star Schema:

DimCustomer → FactMRR ← DimPlan  
DimDate → FactMRR ← DimRegion

Fact table: FactMRR  
Dimensions: DimCustomer, DimDate, DimPlan, DimRegion

## 17. Advanced SQL Requirements
Demonstrate:
- CTEs
- JOINs
- CASE
- LAG/LEAD
- ROW_NUMBER/RANK/DENSE_RANK
- Conditional aggregation
- Date functions
- Running totals
- MoM calculations
- Customer-level revenue changes
- Indexing and execution-plan analysis

## 18. Python Requirements
Perform:
- Data-quality validation
- Missing-value analysis
- Duplicate detection
- EDA
- Distribution analysis
- Revenue trends
- Customer segmentation
- Correlation analysis
- Outlier investigation
- Rolling anomaly detection
- Z-score/IQR
- Optional Isolation Forest

Prefer vectorized Pandas/NumPy operations over unnecessary loops.

## 19. Performance Requirements
### SQL
Avoid unnecessary SELECT *, filter appropriately, use suitable indexes, avoid unnecessary joins, review execution plans, and use SARGable predicates.

### Python
Prefer vectorization, minimize repeated transformations, and use appropriate data types.

### Power BI
Use a star schema, optimize relationships, avoid unnecessary calculated columns, and optimize DAX.

## 20. Non-Functional Requirements
- Accuracy: KPIs must be reproducible and traceable.
- Reliability: Same input should produce consistent results.
- Explainability: Anomalies must have supporting metrics.
- Performance: Dashboard interactions should remain responsive.
- Maintainability: SQL, Python, DAX, and Power Query must be documented.
- Security: Use synthetic/anonymized data for the portfolio.

## 21. AI Governance
Workflow:

Raw Data → Validated Calculations → Detected Pattern → AI Interpretation → Human/Data Analyst Validation → Final Business Insight

## 22. MVP
The MVP must include:
- Customer, subscription, and revenue datasets.
- SQL cleaning and MRR calculations.
- Revenue movement analysis.
- Python EDA.
- Rolling anomaly detection.
- Z-score analysis.
- Executive, revenue, and anomaly Power BI dashboards.
- AI-assisted anomaly explanation.

## 23. Future Enhancements
- Automated monthly refresh.
- Email/Teams anomaly alerts.
- Revenue forecasting.
- Customer churn prediction.
- LLM-powered natural-language querying.
- Automated executive summaries.
- Advanced time-series anomaly detection.
- Automated report generation.

## 24. Project KPIs
Measure, rather than invent:
- Customers analyzed.
- Revenue records processed.
- Anomalies detected.
- Validated anomaly precision.
- SQL execution time.
- Data-quality error rate.
- Dashboard refresh time.
- Percentage of recurring analysis automated.

## 25. Final User Journey
Management opens Power BI → sees MRR movement → anomaly flag appears → selects anomaly → investigates affected plan/region → drills into customers → reviews supporting Python analysis → receives AI-assisted explanation → validates insight → takes business action.

## 26. Definition of Done
- [ ] Raw SaaS datasets available
- [ ] SQL Server database created
- [ ] Data-quality checks implemented
- [ ] MRR calculations validated
- [ ] Revenue movement calculations validated
- [ ] Advanced SQL analysis completed
- [ ] Python EDA completed
- [ ] Anomaly detection implemented
- [ ] Anomaly results validated
- [ ] Star schema implemented
- [ ] DAX measures created
- [ ] Power BI dashboard completed
- [ ] Customer drill-down works
- [ ] AI-assisted explanation implemented
- [ ] AI outputs validated
- [ ] Documentation completed
- [ ] GitHub README completed
- [ ] Interview explanation prepared
- [ ] Three evidence-based resume bullets created

## 27. Final Portfolio Positioning
**An AI-Assisted SaaS Revenue Intelligence & Anomaly Detection Platform built using SQL Server, Python, Power BI, DAX, and statistical anomaly detection.**
