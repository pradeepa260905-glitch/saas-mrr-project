# CloudFlow Analytics — Data Dictionary & Schema Specification

This data dictionary defines the complete schema for the 5 core tables generated for **CloudFlow Analytics**. The schemas are fully optimized for **Microsoft SQL Server (T-SQL)** import and analysis.

---

## 1. Table: `customers`

Stores descriptive customer dimension attributes, geographic segmentation, acquisition channels, and behavioral profiles.

| Column Name | Data Type (T-SQL) | Description | Example | Nullable? | PK? | FK? | Business Rule |
|---|---|---|---|---|---|---|---|
| `customer_id` | `VARCHAR(50)` | Unique alphanumeric identifier for each customer | `CUST-10042` | No | Yes | No | Format: `CUST-XXXXX`, unique per customer |
| `customer_name` | `VARCHAR(150)` | Fictional company name | `Acme Telematics Corp` | No | No | No | Non-empty string |
| `industry` | `VARCHAR(100)` | Primary business industry | `Finance` | No | No | No | Must be from approved industry list |
| `country` | `VARCHAR(100)` | Country of operation | `United States` | No | No | No | Logically associated with `region` |
| `region` | `VARCHAR(50)` | Geographic sales region | `North America` | No | No | No | Enum: `North America`, `Europe`, `APAC`, `LATAM`, `MEA` |
| `company_size` | `VARCHAR(50)` | Employee count headcount band | `51-200` | No | No | No | Enum: `1-10`, `11-50`, `51-200`, `201-500`, `501-1000`, `1000+` |
| `customer_segment` | `VARCHAR(50)` | Commercial market segment | `Mid-Market` | No | No | No | Enum: `SMB`, `Mid-Market`, `Enterprise` |
| `signup_date` | `DATE` | Date customer signed up | `2024-03-15` | No | No | No | Between `2024-01-01` and `2025-12-31` |
| `acquisition_channel` | `VARCHAR(50)` | Channel used to acquire customer | `Outbound Sales` | No | No | No | Enum: `Organic`, `Paid Search`, `Referral`, `Partner`, `Outbound Sales`, `Events`, `Social Media` |
| `customer_behavior_profile`| `VARCHAR(50)` | Assigned behavioral simulation profile | `Growth` | No | No | No | Enum: `Stable`, `Growth`, `High Growth`, `At Risk`, `Churn Prone`, `High Value` |
| `created_at` | `DATETIME2` | System timestamp when record was created | `2024-03-15 09:30:00` | No | No | No | `created_at >= signup_date` |

---

## 2. Table: `plans`

Stores subscription plan tiers, baseline pricing, and billing terms.

| Column Name | Data Type (T-SQL) | Description | Example | Nullable? | PK? | FK? | Business Rule |
|---|---|---|---|---|---|---|---|
| `plan_id` | `VARCHAR(50)` | Unique plan identifier | `PLN-002` | No | Yes | No | Format: `PLN-XXX` |
| `plan_name` | `VARCHAR(50)` | Commercial name of plan tier | `Professional` | No | No | No | Enum: `Starter`, `Professional`, `Business`, `Enterprise` |
| `monthly_price` | `DECIMAL(18,2)` | Base monthly price in USD | `99.00` | No | No | No | Must be $\ge 0$ |
| `annual_price` | `DECIMAL(18,2)` | Discounted annual price in USD | `990.00` | No | No | No | Equal to $10 \times \text{monthly\_price}$ (2 months free) |
| `billing_cycle` | `VARCHAR(20)` | Default billing interval | `Monthly` | No | No | No | Enum: `Monthly`, `Annual` |
| `plan_category` | `VARCHAR(50)` | Market tier grouping | `Standard` | No | No | No | Enum: `Entry`, `Standard`, `Advanced`, `Enterprise` |

---

## 3. Table: `subscriptions`

Stores individual subscription contract instances, plan assignments, start dates, and lifecycle statuses.

| Column Name | Data Type (T-SQL) | Description | Example | Nullable? | PK? | FK? | Business Rule |
|---|---|---|---|---|---|---|---|
| `subscription_id` | `VARCHAR(50)` | Unique subscription record identifier | `SUB-88301` | No | Yes | No | Format: `SUB-XXXXX` |
| `customer_id` | `VARCHAR(50)` | Foreign key referencing customer | `CUST-10042` | No | No | Yes | Must exist in `customers.customer_id` |
| `plan_id` | `VARCHAR(50)` | Foreign key referencing plan | `PLN-002` | No | No | Yes | Must exist in `plans.plan_id` |
| `start_date` | `DATE` | Subscription contract start date | `2024-03-15` | No | No | No | `start_date >= customers.signup_date` |
| `end_date` | `DATE` | Subscription contract end date | `2025-08-31` | Yes | No | No | NULL for active subscriptions; `end_date >= start_date` if populated |
| `monthly_price` | `DECIMAL(18,2)` | Effective contracted monthly price | `99.00` | No | No | No | Must be $\ge 0$ |
| `billing_cycle` | `VARCHAR(20)` | Active billing frequency | `Monthly` | No | No | No | Enum: `Monthly`, `Annual` |
| `status` | `VARCHAR(20)` | Active lifecycle state | `Active` | No | No | No | Enum: `Active`, `Cancelled`, `Upgraded`, `Downgraded` |
| `created_at` | `DATETIME2` | Record creation timestamp | `2024-03-15 09:30:00` | No | No | No | Timestamp of creation |

---

## 4. Table: `monthly_revenue`

Stores the monthly time-series panel data for every customer from 2024-01 through 2025-12 (24 monthly snapshots).

| Column Name | Data Type (T-SQL) | Description | Example | Nullable? | PK? | FK? | Business Rule |
|---|---|---|---|---|---|---|---|
| `customer_id` | `VARCHAR(50)` | Customer identifier | `CUST-10042` | No | Composite | Yes | Foreign key to `customers` |
| `month` | `DATE` | First day of reporting month | `2024-04-01` | No | Composite | No | Format: `YYYY-MM-01` between `2024-01-01` & `2025-12-01` |
| `plan_id` | `VARCHAR(50)` | Active plan during month | `PLN-002` | Yes | No | Yes | NULL if customer churned/inactive in month |
| `mrr` | `DECIMAL(18,2)` | Total active MRR in month | `99.00` | No | No | No | Must be $\ge 0$ |
| `previous_mrr` | `DECIMAL(18,2)` | Total active MRR in prior month ($t-1$) | `0.00` | No | No | No | Equal to $mrr_{t-1}$; $0.00$ for first month |
| `new_mrr` | `DECIMAL(18,2)` | MRR from new signup in month | `99.00` | No | No | No | $>0$ only if $previous\_mrr=0$ and first signup |
| `expansion_mrr` | `DECIMAL(18,2)` | MRR gain from upgrade in month | `0.00` | No | No | No | $>0$ only if $mrr > previous\_mrr > 0$ |
| `contraction_mrr` | `DECIMAL(18,2)` | MRR loss from downgrade in month | `0.00` | No | No | No | $>0$ only if $0 < mrr < previous\_mrr$ |
| `churned_mrr` | `DECIMAL(18,2)` | MRR loss from cancellation in month | `0.00` | No | No | No | $>0$ only if $previous\_mrr > 0$ and $mrr = 0$ |
| `reactivation_mrr` | `DECIMAL(18,2)` | MRR gain from returning customer | `0.00` | No | No | No | $>0$ only if returning after churn |
| `active_flag` | `INT` | Flag indicating active revenue | `1` | No | No | No | `1` if $mrr > 0$, else `0` |

---

## 5. Table: `anomaly_ground_truth`

Stores evaluation metadata for artificially injected revenue anomalies. **Used strictly for measuring anomaly detection accuracy (Precision, Recall, F1-Score).**

| Column Name | Data Type (T-SQL) | Description | Example | Nullable? | PK? | FK? | Business Rule |
|---|---|---|---|---|---|---|---|
| `anomaly_id` | `VARCHAR(50)` | Unique anomaly event identifier | `ANOM-2024-07` | No | Yes | No | Format: `ANOM-YYYY-XX` |
| `anomaly_date` | `DATE` | Month in which anomaly occurred | `2024-07-01` | No | No | No | First day of affected month |
| `anomaly_type` | `VARCHAR(100)` | Categorical anomaly pattern classification | `Enterprise Churn Event` | No | No | No | Enum of 10 supported anomaly patterns |
| `severity` | `VARCHAR(20)` | Business severity rating | `Critical` | No | No | No | Enum: `Normal`, `Warning`, `Critical` |
| `affected_region` | `VARCHAR(50)` | Region impacted by anomaly | `North America` | Yes | No | No | NULL if global/multi-region |
| `affected_plan` | `VARCHAR(50)` | Plan tier impacted | `PLN-004` | Yes | No | No | NULL if all plans affected |
| `affected_segment` | `VARCHAR(50)` | Customer market segment affected | `Enterprise` | Yes | No | No | NULL if all segments affected |
| `affected_customer_count`| `INT` | Count of customer accounts directly manipulated | `14` | No | No | No | Must be $> 0$ |
| `expected_mrr` | `DECIMAL(18,2)` | Uncorrupted expected baseline MRR | `450000.00` | No | No | No | Calculated before anomaly injection |
| `actual_mrr` | `DECIMAL(18,2)` | Corrupted actual MRR after anomaly | `382000.00` | No | No | No | Actual generated value |
| `variance_amount` | `DECIMAL(18,2)` | Dollar variance ($\text{actual} - \text{expected}$) | `-68000.00` | No | No | No | Negative for drop, positive for spike |
| `description` | `VARCHAR(500)` | Narrative explaining injected root cause | `Sudden churn of 14 Enterprise accounts due to competitor promo` | No | No | No | Descriptive text |
