
# Machine Learning Model Card

## CHENQO PharmaRisk Intelligence

**Model:** Pharmaceutical Shipment Disruption Classifier  
**Author:** Cheki Wangchuk  
**Version:** 1.0.0  
**Framework:** Scikit-learn  
**Data Classification:** Synthetic Demonstration Data  
**Deployment Status:** Research and Portfolio Demonstration  

---

## 1. Model Overview

The predictive intelligence component of CHENQO PharmaRisk
Intelligence investigates the application of supervised machine
learning to pharmaceutical shipment disruption classification.

The model estimates disruption probabilities using information
available before shipment outcomes are observed.

Its primary objective is to support transparent, human-led
shipment review prioritization rather than autonomous
operational decision-making.

Two classification algorithms are evaluated:

- Logistic Regression.
- Random Forest.

Logistic Regression was selected as the champion model
based on validation performance.

---

## 2. Intended Use

### 2.1 Primary Objectives

- Estimate synthetic shipment disruption probabilities.
- Identify shipments requiring additional human review.
- Investigate factors associated with disruption risk.
- Evaluate limited review capacity allocation.
- Demonstrate responsible machine learning practices.
- Support exploratory pharmaceutical supply chain analytics.

### 2.2 Intended Users

- Business analysts.
- Supply chain analysts.
- Data scientists.
- Risk management professionals.
- Operations researchers.
- Academic researchers.
- Portfolio reviewers.

### 2.3 Out-of-Scope Uses

The model must not be interpreted as suitable for:

- Autonomous procurement decisions.
- Clinical or patient treatment decisions.
- Actual pharmaceutical supplier certification.
- Regulatory compliance determination.
- Commercial disruption forecasting without external validation.
- Automatic supplier exclusion.
- Real-world financial loss prediction.

---

## 3. Model Architecture

### 3.1 Logistic Regression

Logistic Regression estimates the probability of a binary
shipment disruption outcome.

$$
P(Y=1|X)=
\frac{1}{1+\exp[-(\beta_0+\beta^TX)]}
$$

Where:

- Y represents the shipment disruption outcome.
- X represents the predictor vector.
- Beta represents the estimated model coefficients.

| Configuration | Value |
|---|---|
| Algorithm | Logistic Regression |
| Maximum iterations | 2,000 |
| Random seed | 42 |
| Task | Binary classification |
| Output | Estimated disruption probability |

### 3.2 Random Forest

Random Forest combines multiple decision trees to investigate
nonlinear relationships and interactions between predictors.

| Configuration | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of trees | 250 |
| Maximum tree depth | 10 |
| Minimum samples per leaf | 15 |
| Random seed | 42 |
| Task | Binary classification |

### 3.3 Model Selection

The champion model is selected using validation average
precision as the primary criterion.

Validation ROC-AUC is used as a secondary ranking criterion.

The classification threshold is selected by maximizing
validation F1-score.

Held-out test observations are reserved for final evaluation.

---

## 4. Training Data

### 4.1 Dataset Overview

| Characteristic | Value |
|---|---:|
| Source shipment records | 15,000 |
| Disrupted shipments | 2,706 |
| Overall disruption prevalence | 18.04% |
| Suppliers | 120 |
| Products | 60 |
| Countries | 12 |
| Predictor variables | 16 |
| Prediction target | 1 |
| Data generation seed | 42 |

The dataset is entirely synthetic.

It does not contain observed pharmaceutical company
transactions or actual disruption outcomes.

### 4.2 Prediction Target

The target variable is:

`disruption_flag`

| Value | Interpretation |
|---|---|
| 0 | No recorded synthetic disruption |
| 1 | Recorded synthetic disruption |

### 4.3 Synthetic Target Generation

The underlying synthetic disruption mechanism incorporates
supplier delivery reliability, country vulnerability,
supplier compliance and cold chain requirements.

The model therefore learns relationships within a
predefined synthetic data-generating environment.

Predictive performance must not be interpreted as evidence
that equivalent relationships exist in actual pharmaceutical
supply chains.

---

## 5. Feature Specification

### 5.1 Numerical and Binary Features

| Feature | Description |
|---|---|
| planned_lead_time_days | Planned shipment lead time |
| ordered_units | Ordered shipment quantity |
| years_in_operation | Supplier operating history |
| annual_capacity_units | Illustrative annual supplier capacity |
| on_time_delivery_rate | Synthetic supplier delivery reliability |
| quality_acceptance_rate | Synthetic supplier quality acceptance |
| financial_stability_score | Supplier financial stability |
| compliance_score | Supplier compliance performance |
| geopolitical_risk | Synthetic geopolitical vulnerability |
| logistics_risk | Synthetic logistics vulnerability |
| regulatory_risk | Synthetic regulatory vulnerability |
| country_risk_score | Composite geographic risk |
| cold_chain_required | Cold chain requirement indicator |

### 5.2 Categorical Features

| Feature | Description |
|---|---|
| transport_mode | Shipment transportation method |
| criticality | Product supply continuity importance |
| therapeutic_category | Product therapeutic classification |

### 5.3 Excluded Outcome Variables

The following post-shipment attributes are excluded
from the predictive feature set:

- Actual delivery date.
- Actual lead time.
- Delivery delay.
- Received quantity.
- Disruption reason.
- Observed disruption outcome.

The disruption outcome is used exclusively as the
supervised learning target.

Actual delivery dates are used for temporal partition
eligibility rather than prediction.

---

## 6. Data Preprocessing

The preprocessing pipeline incorporates:

1. Numerical missing value imputation.
2. Numerical feature scaling.
3. Categorical missing value imputation.
4. One-hot encoding.
5. Model fitting.

Preprocessing is fitted using training observations.

The fitted preprocessing pipeline is subsequently applied
to validation and test observations.

This approach reduces preprocessing-related data leakage.

---

## 7. Chronological Validation Design

The dataset is partitioned chronologically rather than
through unrestricted random sampling.

Training and validation observations whose outcomes were
not available before the relevant partition boundary
are excluded.

### 7.1 Partition Summary

| Partition | Records | Percentage |
|---|---:|---:|
| Training | 9,618 | 64.12% |
| Validation | 1,595 | 10.63% |
| Held-out testing | 2,347 | 15.65% |
| Excluded observations | 1,440 | 9.60% |
| **Total** | **15,000** | **100.00%** |

### 7.2 Validation Principles

- Preserve chronological ordering.
- Prevent future outcomes from entering earlier partitions.
- Fit preprocessing using training observations.
- Select classification thresholds using validation data.
- Select the champion model using validation performance.
- Evaluate final performance on held-out observations.

Chronological partitioning improves methodological
discipline but does not establish external validity.

---

## 8. Model Performance

### 8.1 Held-Out Test Comparison

| Evaluation Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 0.5560 | 0.4393 |
| Precision | 0.2158 | 0.1885 |
| Recall | 0.5921 | 0.6757 |
| F1-score | 0.3163 | 0.2947 |
| ROC-AUC | 0.5891 | 0.5573 |
| Average precision | 0.2325 | 0.2015 |
| Brier score | 0.1412 | 0.1434 |

These results describe held-out synthetic test performance.

The champion model was selected using validation results,
not by selecting the highest held-out test score.

### 8.2 Champion Model

| Attribute | Result |
|---|---|
| Selected model | Logistic Regression |
| Test observations | 2,347 |
| Classification threshold | 0.166076 |
| Accuracy | 55.60% |
| Precision | 21.58% |
| Recall | 59.21% |
| F1-score | 31.63% |
| ROC-AUC | 0.5891 |
| Average precision | 0.2325 |
| Baseline average precision | 0.1734 |
| Brier score | 0.1412 |

### 8.3 Baseline Comparison

The prevalence-based average precision baseline is
approximately 0.1734.

The champion model achieves an average precision of
approximately 0.2325.

Absolute improvement:

$$
0.2325-0.1734=0.0591
$$

Relative improvement:

$$
\frac{0.2325-0.1734}{0.1734}\times100
\approx34.1\%
$$

This improvement is limited to the synthetic evaluation
environment.

It does not demonstrate commercial forecasting accuracy.

### 8.4 Performance Interpretation

The champion model demonstrates modest predictive
discrimination.

The ROC-AUC of 0.5891 indicates limited separation
between disrupted and non-disrupted shipments.

The recall of approximately 59.21% indicates that
the selected threshold identifies approximately
six out of ten disrupted test shipments.

The precision of approximately 21.58% indicates
a substantial false-positive review burden.

The model is therefore more appropriate as an
exploratory prioritization component than as an
autonomous classification system.

---

## 9. Evaluation Metrics

### 9.1 Precision

$$
Precision=\frac{TP}{TP+FP}
$$

Measures the proportion of predicted disruptions
that are observed disruptions.

### 9.2 Recall

$$
Recall=\frac{TP}{TP+FN}
$$

Measures the proportion of observed disruptions
identified by the classifier.

### 9.3 F1-Score

$$
F1=2\frac{Precision\times Recall}
{Precision+Recall}
$$

Summarizes the balance between precision and recall.

### 9.4 Accuracy

$$
Accuracy=\frac{TP+TN}{TP+TN+FP+FN}
$$

Accuracy is interpreted cautiously because the
dataset contains imbalanced outcome classes.

### 9.5 ROC-AUC

Measures the ability of the model to rank positive
observations above negative observations across
classification thresholds.

### 9.6 Average Precision

Summarizes precision-recall performance across
classification thresholds.

Average precision is used as the primary model
selection criterion because shipment disruptions
represent the minority outcome class.

### 9.7 Brier Score

$$
BS=\frac{1}{N}\sum_{i=1}^{N}(p_i-y_i)^2
$$

Measures the mean squared difference between
predicted probabilities and observed binary outcomes.

Lower values indicate better probabilistic accuracy.

A low Brier score alone does not establish adequate
probability calibration.

---

## 10. Explainability and Model Interpretation

### 10.1 Permutation Feature Importance

Permutation feature importance evaluates changes
in predictive performance after individual feature
values are randomly permuted.

The method investigates the contribution of
individual predictors to model performance.

### 10.2 Leading Recorded Features

| Rank | Feature |
|---:|---|
| 1 | regulatory_risk |
| 2 | compliance_score |
| 3 | on_time_delivery_rate |
| 4 | cold_chain_required |
| 5 | transport_mode |

These rankings describe model behaviour within
the synthetic evaluation dataset.

### 10.3 Interpretation Limitations

- Feature importance does not establish causality.
- Correlated predictors can affect importance rankings.
- Synthetic generation rules influence model behaviour.
- Composite country risk overlaps with individual country risks.
- Feature importance may vary across datasets.
- Unexpected rankings require further investigation.
- External validation is necessary before operational interpretation.

---

## 11. Risk-Based Shipment Prioritization

Estimated disruption probabilities are converted into
illustrative review categories.

| Estimated Probability | Review Risk Level |
|---|---|
| Below 0.10 | Low |
| 0.10 to below 0.20 | Moderate |
| 0.20 to below 0.35 | High |
| 0.35 and above | Critical |

These categories are separate from the mathematical
supplier and product vulnerability classifications.

The probability thresholds are illustrative and
have not been externally calibrated.

### 11.1 Human Review Framework

| Risk Level | Suggested Review Approach |
|---|---|
| Low | Routine monitoring |
| Moderate | Additional monitoring when appropriate |
| High | Prioritized human review |
| Critical | Prompt investigation and contingency assessment |

These actions describe the intended decision-support
workflow rather than mandatory operational instructions.

### 11.2 Review Capacity Analysis

The platform evaluates the following review capacities:

- Top 1% of ranked shipments.
- Top 5% of ranked shipments.
- Top 10% of ranked shipments.
- Top 20% of ranked shipments.
- Top 30% of ranked shipments.

Disruption capture rate is calculated as:

$$
CaptureRate=
100\frac{DisruptionsIdentified}
{TotalObservedDisruptions}
$$

Review precision is calculated as:

$$
ReviewPrecision=
100\frac{DisruptionsIdentified}
{ShipmentsReviewed}
$$

This analysis demonstrates how limited review resources
can be allocated using model-generated rankings.

---

## 12. Probability Calibration

The predictive intelligence component includes
probability calibration assessment.

Calibration analysis compares:

- Mean predicted disruption probability.
- Observed disruption frequency.

The purpose is to investigate agreement between
estimated probabilities and observed synthetic outcomes.

The presence of calibration curves does not establish
that the model is sufficiently calibrated for
real-world operational decisions.

External calibration and independent validation
would be required before commercial deployment.

---

## 13. Responsible AI and Model Governance

### 13.1 Human Oversight

All model-generated recommendations require
appropriate human interpretation.

The model should not automatically:

- Cancel shipments.
- Reject suppliers.
- Change procurement contracts.
- Allocate essential pharmaceutical products.
- Initiate emergency procurement.
- Make clinical or regulatory decisions.

### 13.2 Fairness Considerations

The model uses synthetic geographic, supplier
and operational characteristics.

No protected demographic characteristics are
intentionally included in the feature set.

However, geographic variables may influence
supplier prioritization.

Geographic risk indicators must not be interpreted
as evidence of actual supplier misconduct or
country-level commercial inferiority.

A formal fairness assessment has not been conducted.

### 13.3 Transparency

The project documents:

- Predictor definitions.
- Model configurations.
- Temporal validation design.
- Model selection criteria.
- Classification thresholds.
- Performance metrics.
- Feature importance.
- Intended uses.
- Methodological limitations.

### 13.4 Model Accountability

The model developer is responsible for documenting
the analytical implementation and its limitations.

Any future operational deployment would require
independent model review, domain expertise,
governance controls and accountable decision owners.

---

## 14. Model Risks and Limitations

| Risk | Description |
|---|---|
| Synthetic data dependence | Model learns from simulated relationships |
| Limited discrimination | ROC-AUC indicates modest predictive ability |
| False positives | Low precision creates additional review burden |
| False negatives | Some disrupted shipments remain unidentified |
| Geographic dependence | Country risk features may influence rankings |
| Feature correlation | Overlapping risk variables affect interpretation |
| Calibration uncertainty | Real-world probability reliability is unknown |
| External validity | No independent commercial dataset evaluation |
| Concept drift | Future changes may invalidate learned relationships |
| Operational suitability | Model is not certified for production decisions |

---

## 15. Model Monitoring Framework

For a future externally validated deployment,
the following monitoring controls are recommended.

| Monitoring Area | Proposed Indicator |
|---|---|
| Data quality | Missing values and schema violations |
| Feature drift | Changes in predictor distributions |
| Outcome drift | Changes in disruption prevalence |
| Discrimination | ROC-AUC and average precision |
| Classification | Precision, recall and F1-score |
| Calibration | Brier score and calibration curves |
| Review effectiveness | Disruption capture and review precision |
| Geographic performance | Performance across supplier regions |
| Operational impact | Human review burden and missed disruptions |
| Governance | Model version and approval records |

These monitoring controls are proposed future
enhancements, not implemented production monitoring.

---

## 16. Model Artifacts

Generated model artifacts are stored in:

`models/trained/`

| Artifact | Description |
|---|---|
| logistic_regression.joblib | Fitted Logistic Regression pipeline |
| random_forest.joblib | Fitted Random Forest pipeline |
| champion_model.joblib | Selected model and associated metadata |

The champion artifact contains model information,
classification threshold, predictor specification
and data classification metadata.

Generated model binaries are excluded from version
control and can be reproduced through the training
pipeline.

Only trusted, locally generated model artifacts
should be loaded.

---

## 17. Analytical Output Files

The predictive pipeline generates the following
processed outputs.

| File | Description |
|---|---|
| ml_model_performance.csv | Model evaluation metrics |
| ml_feature_importance.csv | Permutation feature importance |
| ml_roc_curves.csv | ROC curve coordinates |
| ml_precision_recall_curves.csv | Precision-recall curve coordinates |
| ml_calibration_curves.csv | Probability calibration results |
| ml_shipment_predictions.csv | Held-out shipment prediction register |
| ml_risk_distribution.csv | Predicted risk distribution |
| ml_review_capacity.csv | Review capacity analysis |
| ml_data_partitions.csv | Chronological partition information |
| ml_validation_report.csv | Predictive validation controls |
| ml_model_summary.json | Model development summary |

Output directory:

`data/processed/`

---

## 18. Implementation and Reproducibility

### 18.1 Implementation Files

| File | Responsibility |
|---|---|
| models/predictive_engine.py | Model development and evaluation |
| scripts/06_train_predictive_models.py | Predictive pipeline execution |
| dashboards/predictive.py | Predictive intelligence dashboard |
| tests/test_predictive_engine.py | Independent predictive testing |

### 18.2 Software Environment

| Technology | Version |
|---|---|
| Python | 3.13 |
| Scikit-learn | 1.6.1 |
| Pandas | 2.3.3 |
| NumPy | 2.2.6 |
| SciPy | 1.15.3 |
| DuckDB | 1.3.2 |
| Streamlit | 1.45.1 |

### 18.3 Reproduce the Model

From the project root, execute:

```bash
python scripts/02_generate_pharma_dataset.py
python scripts/03_build_analytical_database.py
python scripts/06_train_predictive_models.py
```

### 18.4 Execute Independent Tests

```bash
python -m pytest tests/test_predictive_engine.py -v
```

### 18.5 Launch the Application

After completing the full analytical pipeline:

```bash
python -m streamlit run app.py
```

---

## 19. Validation Evidence

| Validation Component | Passed Controls |
|---|---:|
| Predictive pipeline validation | 33 |
| Independent predictive tests | 18 |
| **Combined recorded checks** | **51** |

The predictive tests form part of the broader
115-test independent automated testing suite.

The recorded project-wide independent test
execution completed with:

```text
115 passed, 5 warnings in 25.44s
```

The warnings concerned pytest marker registration.

These validation results demonstrate internal
computational consistency for tested components.

They do not establish external predictive validity,
commercial suitability or production readiness.

---

## 20. Predictive Intelligence Dashboard

![Predictive Intelligence](../assets/screenshots/06_predictive_intelligence.png)

The dashboard provides an interactive environment
for investigating:

- Champion model performance.
- Model comparison.
- ROC curves.
- Precision-recall curves.
- Probability calibration.
- Feature importance.
- Shipment risk distribution.
- Review capacity effectiveness.
- Shipment-level risk prioritization.

---

## 21. Future Model Development

Potential improvements include:

- External pharmaceutical supply chain data integration.
- Independent temporal validation.
- Supplier-level generalization testing.
- Geographic subgroup performance evaluation.
- Probability recalibration.
- Cost-sensitive classification.
- Additional feature engineering.
- Hyperparameter optimization.
- Gradient boosting model evaluation.
- SHAP-based local explanations.
- Model drift monitoring.
- Human-in-the-loop feedback integration.

These are proposed enhancements and are not
represented as completed project capabilities.

---

## 22. Model Readiness Assessment

| Readiness Dimension | Assessment |
|---|---|
| Reproducible training pipeline | Implemented |
| Documented predictor specification | Implemented |
| Chronological validation | Implemented |
| Held-out performance evaluation | Implemented |
| Model interpretation | Implemented |
| Risk-based review prioritization | Implemented |
| Internal automated testing | Passed |
| External dataset validation | Not completed |
| Formal fairness assessment | Not completed |
| Production monitoring | Not implemented |
| Commercial deployment certification | Not established |

### Final Model Status

**Research and portfolio demonstration only.**

The model demonstrates an integrated machine learning
workflow with transparent evaluation, interpretation
and responsible decision-support principles.

Its current predictive performance and synthetic
data dependence do not justify autonomous or
production-level pharmaceutical supply chain decisions.

---

## 23. Related Documentation

- [Project README](../README.md)
- [Technical Architecture](ARCHITECTURE.md)
- [Analytical Methodology](METHODOLOGY.md)
- [Data Dictionary](DATA_DICTIONARY.md)
- [Validation Report](VALIDATION_REPORT.md)
- [User Guide](USER_GUIDE.md)
- [Project Limitations](LIMITATIONS.md)

---

**CHENQO PharmaRisk Intelligence**

*Turning Data into Tomorrow*
