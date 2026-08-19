# CloudFlow Analytics — Anomaly Generation & Detection Methodology

This document outlines the synthetic anomaly injection framework, severity classification matrix, statistical/machine-learning detection methodologies, and ground-truth evaluation protocol.

---

## 1. Overview & Anomaly Philosophy

In real-world B2B SaaS, revenue anomalies stem from diverse root causes—ranging from sudden enterprise churn, unexpected plan price adjustments, payment gateway failures, and regional outages to viral adoption spikes.

To make the downstream analytics and AI root-cause analysis meaningful, the synthetic generator injects **10 distinct controlled anomaly patterns** into the 24-month revenue time series.

> [!IMPORTANT]
> **Ground Truth Isolation**: The injected anomaly metadata is recorded strictly in `anomaly_ground_truth.csv`. Downstream SQL analytical queries, Python detection models, and Power BI dashboards have **no access** to this ground truth file. It is reserved exclusively for measuring detection performance (Precision, Recall, F1-Score).

---

## 2. Injected Anomaly Catalog (10 Patterns)

| Anomaly ID | Anomaly Pattern | Targeted Entity | Month | Injection Mechanics | Severity |
|---|---|---|---|---|---|
| `ANOM-2024-04` | **Billing Gateway Outage** | Global SMBs | `2024-04` | 35% of active Starter/Pro monthly renewals fail due to API gateway error (temporary contraction/churn spike). | `Warning` |
| `ANOM-2024-07` | **Mass Enterprise Churn** | Enterprise / North America | `2024-07` | 12 high-value Enterprise accounts cancel simultaneously due to aggressive competitor product launch. | `Critical` |
| `ANOM-2024-09` | **Viral Expansion Spike** | Tech Industry / Growth Segment | `2024-09` | Unplanned viral feature adoption triggers massive upgrade batch from Starter/Pro to Business. | `Warning` |
| `ANOM-2024-11` | **Black Friday Promo Surge** | Global SMBs | `2024-11` | 400% surge in New MRR from discounted annual Starter signups. | `Warning` |
| `ANOM-2025-02` | **LATAM Regional Contraction** | LATAM Region | `2025-02` | Currency devaluation in Brazil/Mexico causes widespread plan downgrades across Mid-Market accounts. | `Warning` |
| `ANOM-2025-05` | **Pro Plan Price Hike Spike** | Professional Plan | `2025-05` | Base price of Pro plan increases by 25%; triggers short-term expansion spike alongside 8% unexpected churn. | `Warning` |
| `ANOM-2025-07` | **Major Account Insolvency** | Logistics / Europe | `2025-07` | Top 2 largest European enterprise logistics clients declare bankruptcy, liquidating $18k/mo in MRR. | `Critical` |
| `ANOM-2025-09` | **Outbound Sales Commission Push**| Outbound Sales Channel | `2025-09` | Q3 SDR incentive push yields abnormal Enterprise close rate (+180% new Enterprise MRR). | `Warning` |
| `ANOM-2025-10` | **APAC Datacenter Outage Churn**| APAC Region | `2025-10` | 48-hour service outage causes immediate churn of 45 Mid-Market accounts in Japan and Singapore. | `Critical` |
| `ANOM-2025-12` | **Year-End Pre-paid Annual Conversion**| High Value Profile | `2025-12` | Massive unexpected shift from monthly to annual pre-paid enterprise contracts (MRR recognition shift). | `Warning` |

---

## 3. Anomaly Severity Matrix

Anomalies are categorized into three severity levels based on dollar variance and business risk:

1. **Normal (Baseline Volatility)**: Deviation within $\pm 1.5$ standard deviations of the 3-month rolling average. Managed as natural operational variance.
2. **Warning**: Deviation between $1.5 \sigma$ and $3.0 \sigma$ (or absolute MRR impact between \$10,000 and \$50,000). Warrants operational investigation by Revenue Operations.
3. **Critical**: Deviation $> 3.0 \sigma$ (or absolute MRR impact $> \$50,000$). Represents material financial impact requiring immediate executive escalation.

---

## 4. Downstream Statistical & ML Detection Framework

The downstream Python engine (`python/04_anomaly_detection.py`) evaluates the revenue panel using 4 detection methods:

### 4.1 Level 1: Rolling Statistics Baseline
- Computes 3-month and 6-month rolling mean $\mu_{\text{rolling}}$ and rolling standard deviation $\sigma_{\text{rolling}}$.
- Defines dynamic control bands: $\text{Expected Upper} = \mu + 2\sigma$, $\text{Expected Lower} = \mu - 2\sigma$.

### 4.2 Level 2: Z-Score Thresholding
- Evaluates standard score:
  $$Z = \frac{\text{Actual MRR}_t - \mu}{\sigma}$$
- Anomaly flagged if $|Z| \ge 2.0$ (Warning) or $|Z| \ge 3.0$ (Critical).

### 4.3 Level 3: Interquartile Range (IQR) Non-Parametric Detection
- Computes First Quartile ($Q1$), Third Quartile ($Q3$), and $IQR = Q3 - Q1$.
- Lower Outer Fence = $Q1 - 1.5 \times IQR$; Upper Outer Fence = $Q3 + 1.5 \times IQR$.

### 4.4 Level 4: Isolation Forest (Multivariate Machine Learning)
- Features: `[mrr_growth_pct, new_mrr, expansion_mrr, contraction_mrr, churned_mrr, active_customers]`.
- Uses Scikit-Learn `IsolationForest(contamination=0.08, random_state=42)` to calculate decision scores and identify complex multivariate anomalies.

---

## 5. Evaluation Protocol

Using `anomaly_ground_truth.csv`, downstream performance is measured via standard classification metrics:

$$\text{Precision} = \frac{TP}{TP + FP}, \quad \text{Recall} = \frac{TP}{TP + FN}, \quad F1 = 2 \times \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}$$

- **True Positive (TP)**: Detected anomaly matches Ground Truth date & segment.
- **False Positive (FP)**: Normal revenue month flagged as anomaly.
- **False Negative (FN)**: Injected anomaly missed by detection engine.
