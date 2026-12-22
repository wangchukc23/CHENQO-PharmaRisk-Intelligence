
# Analytical Methodology

## CHENQO PharmaRisk Intelligence

**Pharmaceutical Supply Chain Risk Intelligence and Decision Support Platform**

**Author:** Cheki Wangchuk  
**Version:** 1.0.0  
**Data Classification:** Synthetic Demonstration Data

---

## 1. Methodological Overview

CHENQO PharmaRisk Intelligence integrates mathematical modelling,
relational data engineering, statistical learning, disruption simulation,
financial analytics and multi-criteria decision analysis within a unified
pharmaceutical supply chain intelligence framework.

The methodology consists of seven complementary analytical components:

1. Synthetic data generation and quality assurance.
2. Relational database engineering and SQL analytics.
3. Mathematical vulnerability assessment.
4. Supply concentration analysis.
5. Operational and financial disruption simulation.
6. Predictive machine learning.
7. Multi-criteria strategic decision support.

The platform is designed for exploratory analysis, methodological
demonstration and human-led decision support rather than autonomous
operational decision-making.

---

## 2. Synthetic Data Generation

The analytical environment uses reproducible synthetic data generated
with a fixed random seed of 42.

### 2.1 Dataset Composition

| Entity | Records |
|---|---:|
| Countries | 12 |
| Suppliers | 120 |
| Products | 60 |
| Supply contracts | 180 |
| Shipments | 15,000 |
| Inventory | 720 |
| **Total** | **16,092** |

The six datasets contain 67 source attributes.

### 2.2 Data Quality Controls

Data validation includes:

- Schema consistency.
- Data type verification.
- Primary key uniqueness.
- Logical foreign key consistency.
- Contract allocation reconciliation.
- Shipment quantity reconciliation.
- Inventory balance verification.
- Numerical range validation.

Thirty data generation controls passed during the recorded execution.

### 2.3 Data Classification

All suppliers, products, transactions, financial values and risk
indicators are synthetic.

The dataset does not represent actual pharmaceutical organizations
or observed commercial transactions.

---

## 3. Relational Data Engineering

DuckDB provides the analytical database infrastructure.

The database contains six business tables and ten analytical SQL views.

### 3.1 Analytical Views

| SQL View | Analytical Purpose |
|---|---|
| vw_executive_kpis | Enterprise performance indicators |
| vw_monthly_shipments | Shipment performance trends |
| vw_supplier_performance | Supplier operational performance |
| vw_country_exposure | Geographic procurement exposure |
| vw_product_concentration | Supplier concentration analysis |
| vw_latest_inventory | Latest inventory availability |
| vw_monthly_shortages | Historical inventory shortages |
| vw_disruption_reasons | Shipment disruption analysis |
| vw_prediction_dataset | Predictive modelling dataset |
| vw_financial_exposure | Financial exposure assessment |

Nine logical relationships are validated across the source entities.

These relationships are not enforced as database foreign key constraints.

Thirty-seven database construction controls passed.

---

## 4. Mathematical Risk Assessment

The project introduces an illustrative Pharmaceutical Supply Chain
Vulnerability Index (PSCVI).

The framework combines normalized supplier, geographic, inventory,
concentration and product-level risk indicators.

### 4.1 Risk Normalization

Risk dimensions are expressed on a common scale from 0 to 100.

Higher values indicate greater modelled vulnerability.

Values outside the permitted range are clipped:

$$
R = \min(100,\max(0,R_{raw}))
$$

### 4.2 Supplier Risk Model

| Risk Dimension | Weight |
|---|---:|
| Delivery risk | 0.25 |
| Geographic risk | 0.20 |
| Compliance risk | 0.20 |
| Financial risk | 0.15 |
| Quality risk | 0.10 |
| Lead time risk | 0.10 |
| **Total** | **1.00** |

Supplier vulnerability is calculated as:

$$
SR_i = \sum_{j=1}^{6} w_j r_{ij}
$$

Where:

- $SR_i$ is the vulnerability score of supplier $i$.
- $w_j$ is the weight assigned to risk dimension $j$.
- $r_{ij}$ is the normalized risk dimension score.

### 4.3 Supplier Risk Transformations

Delivery risk:

$$
R_D = 100\left(\frac{1-OTD}{0.30}\right)
$$

Quality risk:

$$
R_Q = 100\left(\frac{1-QAR}{0.10}\right)
$$

Compliance risk:

$$
R_C = 100-CS
$$

Financial risk:

$$
R_F = 100-FS
$$

Lead time risk:

$$
R_L = 100\left(\frac{LT-7}{53}\right)
$$

Where:

- OTD is the supplier on-time delivery rate.
- QAR is the quality acceptance rate.
- CS is the compliance score.
- FS is the financial stability score.
- LT is the average lead time in days.

All transformed scores are clipped to the interval from 0 to 100.

Geographic risk is obtained from the synthetic country risk score.

### 4.4 Country Risk Model

The country risk score combines geopolitical, logistics and regulatory
risk indicators:

$$
CR = 0.40G + 0.35L + 0.25R
$$

Where G, L and R represent the corresponding normalized country risks.

### 4.5 Product Vulnerability Model

| Risk Dimension | Weight |
|---|---:|
| Supplier vulnerability | 0.30 |
| Supplier concentration | 0.20 |
| Inventory risk | 0.25 |
| Product criticality | 0.15 |
| Cold chain risk | 0.10 |
| **Total** | **1.00** |

Product vulnerability is calculated as:

$$
PR_p = \sum_{j=1}^{5} v_j r_{pj}
$$

Supplier vulnerability is aggregated using contract allocation shares.

Product criticality scores are assigned as follows:

| Criticality | Score |
|---|---:|
| Standard | 25 |
| Essential | 60 |
| Critical | 100 |

Cold chain risk is represented by a binary score of 0 or 100.

Inventory risk reflects inventory coverage relative to the specified
safety stock requirement.

### 4.6 Enterprise Vulnerability Index

The enterprise vulnerability index aggregates product vulnerability
scores using monthly demand value weights:

$$
PSCVI =
\frac{\sum_{p=1}^{n} D_p PR_p}
{\sum_{p=1}^{n} D_p}
$$

Where $D_p$ is the monthly demand value of product $p$.

### 4.7 Risk Classification

| Score Interval | Classification |
|---|---|
| 0 to below 25 | Low |
| 25 to below 50 | Moderate |
| 50 to below 75 | High |
| 75 to 100 | Critical |

These weights, transformations and thresholds are illustrative
modelling assumptions and have not been externally calibrated.

---

## 5. Supply Concentration Analysis

Supplier concentration is evaluated using the
Herfindahl-Hirschman Index.

$$
HHI_p = \sum_{i=1}^{n}s_{pi}^{2}
$$

Where $s_{pi}$ represents the allocation share of supplier $i$
for product $p$.

### 5.1 Effective Supplier Count

$$
N_{effective} = \frac{1}{HHI_p}
$$

A higher effective supplier count indicates a more diversified
allocation structure.

### 5.2 Normalized Concentration Risk

Each product has three distinct contracted suppliers.

The theoretical minimum HHI under equal allocation is therefore
one-third.

$$
R_{concentration} =
100\left(\frac{HHI_p-1/3}{1-1/3}\right)
$$

The result is clipped to the range from 0 to 100.

Supplier concentration is interpreted as an exposure indicator,
not a complete measure of supply network resilience.

---

## 6. Disruption Simulation

The simulation framework evaluates potential operational and financial
consequences of pharmaceutical supply interruptions.

### 6.1 Scenario Parameters

| Parameter | Description |
|---|---|
| Affected geography | Country or global network |
| Severity | Proportion of affected supply lost |
| Duration | Disruption period in days |
| Demand surge | Proportional increase in demand |
| Mitigation strategy | Selected recovery approach |

### 6.2 Default Scenarios

| Scenario | Severity | Duration | Demand Surge |
|---|---:|---:|---:|
| India disruption | 60% | 30 days | 5% |
| China disruption | 80% | 45 days | 10% |
| Germany disruption | 50% | 30 days | 0% |
| Global logistics disruption | 35% | 30 days | 10% |
| Global demand surge | 0% | 60 days | 40% |
| Severe global disruption | 70% | 90 days | 25% |

### 6.3 Baseline Demand

$$
D_b = D_m\frac{T}{30}
$$

Where:

- $D_b$ is baseline demand during the scenario.
- $D_m$ is monthly demand.
- $T$ is scenario duration in days.

### 6.4 Scenario Demand

$$
D_s = D_b(1+g)
$$

Where $g$ is the proportional demand surge.

### 6.5 Supply Loss

Baseline supply is assumed to equal baseline demand.

$$
L_s = S_b \times a \times q
$$

Where:

- $S_b$ is baseline supply.
- $a$ is the affected supplier allocation share.
- $q$ is disruption severity.

### 6.6 Remaining Supply

$$
S_r = S_b-L_s
$$

### 6.7 Pre-Mitigation Shortage

$$
Q_0 = \max(0,D_s-S_r-I)
$$

Where $I$ represents available inventory.

### 6.8 Mitigation Strategies

| Strategy | Alternative Recovery | Emergency Recovery |
|---|---:|---:|
| No Mitigation | 0% | 0% |
| Alternative Sourcing | 50% | 0% |
| Emergency Procurement | 0% | 60% |
| Combined Response | 50% | 60% |

Alternative sourcing recovery is constrained by supply loss,
unaffected baseline supply and remaining shortage.

Emergency procurement recovery is applied to the shortage remaining
after alternative sourcing.

These percentages are modelling assumptions, not observed
supplier recovery rates.

### 6.9 Final Shortage

$$
Q_f = \max(0,Q_0-R_a-R_e)
$$

Where:

- $R_a$ is alternative sourcing recovery.
- $R_e$ is emergency procurement recovery.

### 6.10 Demand Fulfilment

$$
FR = 100\left(\frac{D_s-Q_f}{D_s}\right)
$$

The simulation evaluates 24 combinations of six scenarios
and four mitigation strategies.

---

## 7. Financial Impact Assessment

The financial model estimates economic consequences associated
with unfulfilled demand and incremental mitigation expenditure.

### 7.1 Revenue Exposure

$$
RE = Q_f \times P
$$

Where $P$ is the product selling price.

### 7.2 Lost Contribution Margin

$$
LCM = Q_f(P-C)
$$

Where $C$ is the product unit cost.

### 7.3 Incremental Mitigation Cost

Alternative sourcing carries an assumed 20% unit cost premium.

Emergency procurement carries an assumed 45% unit cost premium.

$$
MC = 0.20CR_a + 0.45CR_e
$$

### 7.4 Total Economic Impact

$$
EI = LCM + MC
$$

Revenue exposure is reported separately to avoid double counting
revenue and contribution margin losses.

### 7.5 Net Mitigation Benefit

$$
NMB = EI_0-EI_m
$$

Where:

- $EI_0$ is economic impact without mitigation.
- $EI_m$ is economic impact under the selected strategy.

A positive value indicates a modelled economic improvement
relative to the unmitigated scenario.

Financial estimates are illustrative and do not represent
realized commercial losses or savings.

---

## 8. Predictive Machine Learning

The predictive component investigates shipment disruption
classification using pre-shipment information.

### 8.1 Target Variable

The binary disruption indicator represents:

- 0: No recorded synthetic disruption.
- 1: Recorded synthetic disruption.

### 8.2 Predictor Variables

Sixteen predictors are used.

| Predictor | Type |
|---|---|
| planned_lead_time_days | Numerical |
| ordered_units | Numerical |
| years_in_operation | Numerical |
| annual_capacity_units | Numerical |
| on_time_delivery_rate | Numerical |
| quality_acceptance_rate | Numerical |
| financial_stability_score | Numerical |
| compliance_score | Numerical |
| geopolitical_risk | Numerical |
| logistics_risk | Numerical |
| regulatory_risk | Numerical |
| country_risk_score | Numerical |
| cold_chain_required | Binary |
| transport_mode | Categorical |
| criticality | Categorical |
| therapeutic_category | Categorical |

Post-shipment outcomes are excluded from predictor variables.

### 8.3 Chronological Data Partitioning

| Partition | Records |
|---|---:|
| Training | 9,618 |
| Validation | 1,595 |
| Held-out testing | 2,347 |
| Excluded observations | 1,440 |
| **Total** | **15,000** |

Training and validation observations whose outcomes were not
available before the relevant partition boundary are excluded.

### 8.4 Preprocessing

The preprocessing pipeline incorporates:

- Numerical missing value imputation.
- Numerical feature scaling.
- Categorical missing value imputation.
- One-hot encoding.

Preprocessing is fitted using training data.

### 8.5 Logistic Regression

The logistic regression model estimates disruption probability:

$$
P(Y=1|X)=
\frac{1}{1+\exp[-(\beta_0+\beta^TX)]}
$$

The model provides a transparent probabilistic classification
baseline.

### 8.6 Random Forest

The Random Forest classifier combines multiple decision trees
to investigate nonlinear relationships and feature interactions.

The model uses:

- 250 decision trees.
- Maximum tree depth of 10.
- Minimum leaf size of 15.
- Random seed of 42.

### 8.7 Model Selection

Classification thresholds are selected using validation F1-score.

Champion model selection prioritizes validation average precision,
with ROC-AUC as the secondary ranking criterion.

The held-out test set is used for final performance evaluation.

### 8.8 Evaluation Metrics

The evaluation framework includes:

- Accuracy.
- Balanced accuracy.
- Precision.
- Recall.
- F1-score.
- ROC-AUC.
- Average precision.
- Brier score.
- Confusion matrix.
- Probability calibration.

### 8.9 Champion Model Results

Logistic Regression was selected as the champion model.

| Metric | Held-Out Test Result |
|---|---:|
| Test observations | 2,347 |
| Classification threshold | 0.166076 |
| Accuracy | 0.5560 |
| Precision | 0.2158 |
| Recall | 0.5921 |
| F1-score | 0.3163 |
| ROC-AUC | 0.5891 |
| Average precision | 0.2325 |
| Baseline average precision | 0.1734 |

The model demonstrates modest predictive discrimination.

Its performance does not justify autonomous operational decisions.

### 8.10 Model Interpretation

Permutation feature importance is used to assess changes in
predictive performance when individual features are permuted.

Feature importance does not establish causal relationships.

### 8.11 Shipment Review Prioritization

Shipments are ranked according to estimated disruption probability.

Review capacity analysis evaluates the proportion of observed
disruptions captured under different review capacity limits.

This framework demonstrates human-led risk prioritization.

---

## 9. Multi-Criteria Decision Analysis

The decision framework compares mitigation strategies using economic
performance and supply continuity.

### 9.1 Decision Criteria

Three primary criteria are considered:

1. Total economic impact.
2. Final shortage units.
3. Critical products experiencing shortages.

Lower values represent preferable outcomes for all three criteria.

### 9.2 Score Normalization

Each criterion is transformed into a 0-to-100 performance score:

$$
S_i =
100\frac{x_{max}-x_i}{x_{max}-x_{min}}
$$

If all strategy values are equal within numerical tolerance,
each strategy receives a score of 100 for that criterion.

### 9.3 Continuity Score

$$
CS = 0.50SS + 0.50CCS
$$

Where:

- SS is the normalized shortage performance score.
- CCS is the normalized critical product continuity score.

### 9.4 Composite Decision Score

$$
DS = (1-w)ES+wCS
$$

Where:

- ES is the economic performance score.
- CS is the supply continuity score.
- w is the management-selected continuity weight.

### 9.5 Strategy Ranking

Strategies are ranked by descending composite decision score.

Ties are resolved using:

1. Fewer critical products experiencing shortages.
2. Lower final shortage units.
3. Lower total economic impact.

The ranking is conditional on the selected scenario, criteria
and management preferences.

It does not establish a universally optimal mitigation strategy.

---

## 10. Analytical Validation

### 10.1 Pipeline Validation

| Component | Passed Controls |
|---|---:|
| Data generation | 30 |
| Database construction | 37 |
| Risk assessment | 20 |
| Disruption simulation | 208 |
| Predictive analytics | 33 |
| **Total** | **328** |

### 10.2 Independent Automated Testing

| Component | Passed Tests |
|---|---:|
| Data integrity | 37 |
| Risk engine | 24 |
| Simulation engine | 19 |
| Predictive engine | 18 |
| Financial decision framework | 17 |
| **Total** | **115** |

The recorded independent test execution completed with:

```text
115 passed, 5 warnings in 25.44s
```

The warnings concerned pytest marker registration.

The combined 443 successful checks may overlap in coverage.

Final dashboard integration acceptance remains subject to verification.

---

## 11. Reproducibility

The analytical pipeline can be reproduced by executing the following
scripts sequentially from the project root:

```bash
python scripts/02_generate_pharma_dataset.py
python scripts/03_build_analytical_database.py
python scripts/04_execute_risk_assessment.py
python scripts/05_execute_disruption_simulation.py
python scripts/06_train_predictive_models.py
python -m pytest tests -v --tb=short
```

The dashboard can be launched using:

```bash
python -m streamlit run app.py
```

---

## 12. Methodological Limitations

- All business data are synthetic.
- Risk weights have not been empirically calibrated.
- Risk scores are not probabilities of disruption.
- Risk-adjusted monetary values are not expected financial losses.
- Inventory records are generated independently of shipment receipts.
- Baseline supply is assumed to equal baseline demand.
- Supplier capacity constraints are simplified.
- Mitigation recovery rates and cost premiums are assumed.
- Predictive models demonstrate modest discrimination.
- Synthetic data evaluation does not establish external validity.
- Financial estimates are conditional on scenario assumptions.
- Strategic recommendations require human review.

---

## 13. Related Documentation

- [Project README](../README.md)
- [Technical Architecture](ARCHITECTURE.md)
- [Data Dictionary](DATA_DICTIONARY.md)
- [Machine Learning Model Card](MODEL_CARD.md)
- [Validation Report](VALIDATION_REPORT.md)
- [User Guide](USER_GUIDE.md)
- [Project Limitations](LIMITATIONS.md)

---

**CHENQO PharmaRisk Intelligence**

*Turning Data into Tomorrow*
