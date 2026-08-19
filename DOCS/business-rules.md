# CloudFlow Analytics — Business Specification & Business Rules

## 1. Company Overview & Business Model
**Company Name:** CloudFlow Analytics  
**Industry:** B2B SaaS Customer & Revenue Intelligence  
**Business Model:** Recurring Subscription SaaS (Monthly and Annual Billing Cycles)  
**Target Market:** Global B2B companies across SMB, Mid-Market, and Enterprise tiers.

CloudFlow Analytics provides cloud-based real-time telemetry, user behavior modeling, and revenue analytics. Customers sign up for tier-based subscription packages.

---

## 2. Customer Segmentation & Dimensions

### 2.1 Customer Segments
1. **SMB (Small & Medium Business)**: 1 – 50 employees, self-serve onboarding, lower contract values, higher churn probability.
2. **Mid-Market**: 51 – 500 employees, hybrid sales-assisted/self-serve, moderate contract values, balanced retention.
3. **Enterprise**: 501+ employees, high-touch dedicated sales teams, multi-seat licenses, high contract values, low baseline churn, high expansion potential.

### 2.2 Industries
- Technology
- Finance & Fintech
- Healthcare & Life Sciences
- Retail & E-Commerce
- Manufacturing
- Education
- Logistics & Supply Chain
- Professional Services

### 2.3 Regions & Countries
- **North America**: United States, Canada
- **Europe**: United Kingdom, Germany, France, Netherlands
- **APAC**: Australia, Japan, Singapore, India
- **LATAM**: Brazil, Mexico
- **MEA**: United Arab Emirates, South Africa

### 2.4 Acquisition Channels
- **Organic**: Direct web traffic, SEO.
- **Paid Search**: Google Ads, LinkedIn Ads.
- **Referral**: Peer recommendations, review sites (G2, Capterra).
- **Partner**: Integration marketplaces, reseller network.
- **Outbound Sales**: SDR/BDR outbound campaigns (predominantly Mid-Market & Enterprise).
- **Events**: Industry conferences, webinars.
- **Social Media**: Organic & sponsored social content.

---

## 3. Plans & Pricing Structure

| Plan ID | Plan Name | Monthly Price ($) | Annual Price ($/yr) | Billing Cycle | Target Segment | Max Seats / Limits |
|---|---|---|---|---|---|---|
| `PLN-001` | Starter | $29.00 | $290.00 | Monthly / Annual | SMB | 5 seats |
| `PLN-002` | Professional | $99.00 | $990.00 | Monthly / Annual | SMB / Mid-Market | 20 seats |
| `PLN-003` | Business | $249.00 | $2,490.00 | Monthly / Annual | Mid-Market | 50 seats |
| `PLN-004` | Enterprise | $799.00 | $7,990.00 | Monthly / Annual | Enterprise | Unlimited seats + SLA |

*Note: For annual plans, the Monthly Recurring Revenue (MRR) equivalent is calculated as $\frac{\text{Annual Price}}{12}$.*

---

## 4. Customer Lifecycle & Behavior Profiles

### 4.1 Customer Behavior Profiles
Each customer is assigned a behavioral profile upon creation, dictating their probability matrix for expansion, contraction, churn, and reactivation:
- **Stable**: Consistent usage, low churn probability ($<0.5\%$/month), low upgrade frequency.
- **Growth**: Active adoption, moderate-to-high upgrade probability ($2-4\%$/month), minimal contraction.
- **High Growth**: Rapid scaling, frequent upgrades to higher plan tiers, zero contraction.
- **At Risk**: Declining platform engagement, high contraction risk ($5\%$/month) and churn risk ($8\%$/month).
- **Churn Prone**: Price-sensitive SMBs with volatile usage, high monthly churn probability ($12\%$/month).
- **High Value**: Enterprise accounts with multi-year commitments, custom add-ons, near-zero churn.

---

## 5. Subscription Lifecycle Events & Rules

1. **New Subscription**: Initiated when a customer signs up for the first time or activates a plan ($MRR_{prev} = 0 \Rightarrow MRR_{curr} > 0$).
2. **Upgrade (Expansion)**: Customer moves from a lower-priced plan to a higher-priced plan, or increases seats/add-ons ($MRR_{curr} > MRR_{prev} > 0$).
3. **Downgrade (Contraction)**: Customer moves from a higher-priced plan to a lower-priced plan ($0 < MRR_{curr} < MRR_{prev}$).
4. **Cancellation (Churn)**: Customer cancels their active subscription or fails payment past grace period ($MRR_{prev} > 0 \Rightarrow MRR_{curr} = 0$).
5. **Reactivation**: Previously churned customer signs up for a new subscription after $\ge 1$ month of zero MRR ($MRR_{prev} = 0$, historical $MRR > 0 \Rightarrow MRR_{curr} > 0$).

---

## 6. MRR & Revenue Movement Business Logic

### 6.1 Core Definitions & Math Formulas

- **Monthly Recurring Revenue (MRR)**: Sum of all active monthly normalized subscription revenues at month $t$.
  $$MRR_t = \sum_{i \in \text{Active Customers}} \text{mrr}_{i, t}$$
- **Annual Recurring Revenue (ARR)**:
  $$ARR_t = MRR_t \times 12$$
- **New MRR**: MRR generated from brand-new customers who signed up in month $t$.
  $$\text{New MRR}_t = \sum_{i} \Big(\text{mrr}_{i, t} \;\Big|\; \text{mrr}_{i, t-1} = 0 \text{ AND } \text{IsFirstSubscription}_i = \text{True}\Big)$$
- **Expansion MRR**: Additional MRR generated from existing active customers upgrading their plans in month $t$.
  $$\text{Expansion MRR}_t = \sum_{i} \Big(\text{mrr}_{i, t} - \text{mrr}_{i, t-1} \;\Big|\; \text{mrr}_{i, t-1} > 0 \text{ AND } \text{mrr}_{i, t} > \text{mrr}_{i, t-1}\Big)$$
- **Contraction MRR**: Revenue loss from existing customers downgrading their plans in month $t$ (expressed as a positive scalar for loss reporting).
  $$\text{Contraction MRR}_t = \sum_{i} \Big(\text{mrr}_{i, t-1} - \text{mrr}_{i, t} \;\Big|\; \text{mrr}_{i, t-1} > 0 \text{ AND } 0 < \text{mrr}_{i, t} < \text{mrr}_{i, t-1}\Big)$$
- **Churned MRR**: Complete revenue loss from active customers who cancelled in month $t$.
  $$\text{Churned MRR}_t = \sum_{i} \Big(\text{mrr}_{i, t-1} \;\Big|\; \text{mrr}_{i, t-1} > 0 \text{ AND } \text{mrr}_{i, t} = 0\Big)$$
- **Reactivation MRR**: MRR from returning customers who previously churned.
  $$\text{Reactivation MRR}_t = \sum_{i} \Big(\text{mrr}_{i, t} \;\Big|\; \text{mrr}_{i, t-1} = 0 \text{ AND } \exists k < t-1 : \text{mrr}_{i, k} > 0\Big)$$
- **Net New MRR**:
  $$\text{Net New MRR}_t = \text{New MRR}_t + \text{Expansion MRR}_t + \text{Reactivation MRR}_t - \text{Contraction MRR}_t - \text{Churned MRR}_t$$
- **Net Revenue Retention (NRR %)**:
  $$NRR_t = \frac{MRR_{t-1} + \text{Expansion}_t - \text{Contraction}_t - \text{Churn}_t}{MRR_{t-1}} \times 100$$
- **Average Revenue Per User (ARPU)**:
  $$ARPU_t = \frac{MRR_t}{\text{Active Customers}_t}$$

### 6.2 Strict Revenue Reconciliation Rule
For every customer $i$ and month $t$:
$$\text{mrr}_{i, t} = \text{mrr}_{i, t-1} + \text{new\_mrr}_{i, t} + \text{expansion\_mrr}_{i, t} + \text{reactivation\_mrr}_{i, t} - \text{contraction\_mrr}_{i, t} - \text{churned\_mrr}_{i, t}$$
This identity must strictly hold across all records.

---

## 7. Seasonality & Business Dynamics
1. **Q1 Budget Flush (January)**: Spike in New Enterprise & Mid-Market subscriptions (+15% baseline signup boost).
2. **Summer Slowdown (July – August)**: Slightly elevated contraction/churn rates in European SMBs (+10% contraction).
3. **Q4 Fiscal Year-End Push (November – December)**: Higher Enterprise expansion rates (+25% expansion MRR) and pre-paid annual conversions.

---

## 8. Data Quality Rules & Constraints
1. **Primary Key Uniqueness**: `customer_id`, `plan_id`, `subscription_id`, and composite `(customer_id, month)` in `monthly_revenue` must be strictly unique.
2. **Foreign Key Integrity**: Every `subscription` and `monthly_revenue` record must reference a valid `customer_id` and `plan_id`.
3. **Non-Negativity**: MRR, price, and movement metrics must be $\ge 0$.
4. **Date Rationality**: `signup_date` $\le$ `start_date` $\le$ `end_date` (or `end_date` is NULL).
5. **No Ghost Revenue**: Revenue cannot be active (`mrr > 0`) for months prior to `signup_date` or after subscription termination unless reactivated.
