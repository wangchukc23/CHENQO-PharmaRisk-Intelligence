
# Project Limitations, Assumptions and Responsible Use

## CHENQO PharmaRisk Intelligence

**Pharmaceutical Supply Chain Risk Intelligence and Decision Support Platform**

**Author:** Cheki Wangchuk  
**Version:** 1.0.0  
**Document Classification:** Analytical Governance and Risk Disclosure  
**Data Classification:** Synthetic Demonstration Data  
**Deployment Status:** Research and Portfolio Demonstration  

---

## 1. Executive Statement

CHENQO PharmaRisk Intelligence is an independently
implemented analytical portfolio project demonstrating
the integration of relational data engineering,
mathematical risk modelling, disruption simulation,
machine learning, financial analytics and interactive
decision-support systems.

The platform provides a structured environment for
investigating pharmaceutical supply chain vulnerability
and hypothetical disruption consequences.

However, the project operates within a synthetic
analytical environment and incorporates simplified
mathematical and operational assumptions.

Its findings must not be interpreted as externally
validated commercial forecasts, clinical recommendations
or actual pharmaceutical supply chain intelligence.

This document establishes the analytical boundaries,
methodological assumptions, known limitations and
responsible usage requirements of the platform.

---

## 2. Scope of the Platform

### 2.1 Implemented Capabilities

| Analytical Capability | Implementation Status |
|---|---|
| Synthetic data generation | Implemented |
| Relational database engineering | Implemented |
| SQL-based analytical views | Implemented |
| Supplier vulnerability assessment | Implemented |
| Product vulnerability assessment | Implemented |
| Geographic exposure analysis | Implemented |
| Inventory risk assessment | Implemented |
| Disruption scenario simulation | Implemented |
| Mitigation strategy comparison | Implemented |
| Financial impact estimation | Implemented |
| Supervised machine learning | Implemented |
| Permutation feature importance | Implemented |
| Risk-based shipment prioritization | Implemented |
| Multi-criteria decision analysis | Implemented |
| Interactive Streamlit dashboards | Implemented |
| Automated analytical validation | Implemented |

### 2.2 Capabilities Outside the Current Scope

| Capability | Current Status |
|---|---|
| Real-time pharmaceutical market intelligence | Not implemented |
| External commercial dataset validation | Not performed |
| Live geopolitical risk monitoring | Not implemented |
| Real-time shipment tracking | Not implemented |
| Pharmaceutical regulatory certification | Not established |
| Clinical decision support | Outside scope |
| Autonomous procurement execution | Not implemented |
| Full network optimization | Not implemented |
| Reinforcement learning | Not implemented |
| Production model monitoring | Not implemented |
| Enterprise ERP integration | Not implemented |
| Production security certification | Not established |

The current implementation should be evaluated
according to its documented analytical scope.

---

## 3. Assumption Register

The following assumptions define the principal
analytical environment.

| ID | Category | Assumption | Potential Consequence |
|---|---|---|---|
| A01 | Data | All source records are synthetic | Limited external validity |
| A02 | Geography | Country risk scores are predefined | No real-time geopolitical accuracy |
| A03 | Suppliers | Supplier characteristics are simulated | No actual supplier reliability assessment |
| A04 | Products | Product criticality is assigned illustratively | No clinical prioritization validity |
| A05 | Procurement | Each product has three contracted suppliers | Simplified supplier network structure |
| A06 | Contracts | Allocation shares represent baseline dependencies | Actual contractual restrictions are omitted |
| A07 | Inventory | Replenishment is generated independently of shipments | No integrated physical stock ledger |
| A08 | Demand | Baseline demand is represented by monthly product demand | Limited demand variability |
| A09 | Supply | Baseline scenario supply equals baseline demand | Simplified supply-demand equilibrium |
| A10 | Disruption | Severity represents proportional supply loss | Simplified disruption behaviour |
| A11 | Recovery | Mitigation recovery rates are predefined | Recovery feasibility is not externally validated |
| A12 | Finance | Unit acquisition and selling prices are predefined | Financial estimates are illustrative |
| A13 | Risk | Risk dimensions use fixed weights | Results depend on subjective assumptions |
| A14 | Prediction | Disruption outcomes follow synthetic generation rules | Model learns simulated relationships |
| A15 | Decision | Management preferences are represented by numerical weights | Simplified organizational decision-making |
| A16 | Time | Scenario duration is represented using simplified monthly scaling | Calendar and seasonal effects are limited |

The assumption register should be reviewed whenever
the analytical framework is modified.

---

## 4. Synthetic Data Limitations

### 4.1 Data Origin

The project contains 16,092 synthetic records
distributed across six relational entities.

| Entity | Records |
|---|---:|
| Countries | 12 |
| Suppliers | 120 |
| Products | 60 |
| Supply contracts | 180 |
| Shipments | 15,000 |
| Inventory | 720 |
| **Total** | **16,092** |

The dataset was generated using controlled
randomization and predefined business rules.

It does not represent records obtained from
actual pharmaceutical manufacturers, distributors,
healthcare institutions or regulatory authorities.

### 4.2 External Representativeness

The synthetic dataset does not establish:

- Actual pharmaceutical procurement patterns.
- Observed supplier reliability.
- Real-world disruption frequencies.
- Actual country-level pharmaceutical dependencies.
- Commercial inventory practices.
- Real-world product shortage distributions.
- Actual pharmaceutical acquisition costs.
- Observed transportation expenditure.

### 4.3 Synthetic Distribution Dependence

Analytical findings depend on the distributions
and relationships implemented within the data generator.

Changes to generation parameters may materially
alter the resulting risk assessments, simulation
outcomes and predictive performance.

### 4.4 Random Seed Dependence

The documented generation seed is 42.

A fixed seed supports reproducibility but does
not demonstrate robustness across alternative
synthetic populations.

Future sensitivity testing should evaluate
multiple independently generated datasets.

### 4.5 Temporal Coverage

Shipment orders cover 2024–2025.

Inventory records cover 2025.

These periods represent synthetic reporting
windows rather than actual historical observations.

---

## 5. Geographic Risk Limitations

### 5.1 Country Risk Construction

Country risk is calculated using three
illustrative risk dimensions.

| Dimension | Weight |
|---|---:|
| Geopolitical risk | 40% |
| Logistics risk | 35% |
| Regulatory risk | 25% |

The composite score is:

$$
CR=0.40G+0.35L+0.25R
$$

The weights are predefined analytical assumptions.

### 5.2 Geographic Interpretation

The country risk indicators do not incorporate
live or independently validated information concerning:

- Armed conflicts.
- International trade restrictions.
- Sanctions.
- Political instability.
- Regulatory policy changes.
- Port congestion.
- Natural disasters.
- Transportation infrastructure disruptions.
- Pharmaceutical manufacturing capacity.

### 5.3 Geographic Aggregation

Country-level indicators may conceal substantial
variation between suppliers, facilities, regions
and transportation corridors.

The model does not provide facility-level
geographic vulnerability assessments.

### 5.4 Responsible Geographic Usage

Synthetic country risk rankings must not be
interpreted as evidence of actual national
commercial reliability or supplier misconduct.

Country-level indicators should not be used
as the sole basis for supplier exclusion.

---

## 6. Supplier and Procurement Limitations

### 6.1 Supplier Characteristics

Supplier operational and financial characteristics
are generated synthetically.

The platform does not verify actual:

- Financial statements.
- Manufacturing certifications.
- Quality inspection reports.
- Regulatory compliance records.
- Production facilities.
- Delivery service agreements.
- Supplier ownership structures.
- Business continuity plans.

### 6.2 Supplier Capacity

Annual supplier capacity is included as a
descriptive attribute.

The simulation does not enforce comprehensive
supplier capacity constraints across all
products and procurement contracts.

Consequently, simulated recovery volumes
may exceed what would be operationally
feasible in an actual supply network.

### 6.3 Contract Structure

Each product is assigned three distinct
contracted suppliers.

This structure simplifies the diversity
of real pharmaceutical procurement networks.

Actual contracts may include:

- Exclusive sourcing agreements.
- Minimum order quantities.
- Volume commitments.
- Price escalation clauses.
- Supplier qualification requirements.
- Geographic sourcing restrictions.
- Product-specific regulatory conditions.

These restrictions are not comprehensively modelled.

### 6.4 Supplier Dependency

Supplier allocation shares represent simplified
baseline procurement dependencies.

The model does not capture shared upstream
manufacturers or common raw material suppliers.

Multiple direct suppliers may depend on the
same upstream production facility in practice.

---

## 7. Pharmaceutical Product Limitations

### 7.1 Product Criticality

Products are classified into three
illustrative criticality categories.

| Category | Assigned Risk Score |
|---|---:|
| Standard | 25 |
| Essential | 60 |
| Critical | 100 |

These classifications are not derived from
clinical evidence or regulatory essential
medicine classifications.

### 7.2 Clinical Substitutability

The model does not evaluate:

- Therapeutic equivalence.
- Clinical substitution.
- Dosage requirements.
- Patient-specific medical needs.
- Treatment interruption consequences.
- Alternative formulation availability.

Product shortages therefore cannot be
translated directly into patient outcomes.

### 7.3 Cold Chain Requirements

Cold chain requirements are represented
through simplified binary indicators.

The model does not simulate:

- Temperature excursions.
- Refrigeration equipment failures.
- Product stability curves.
- Validated transportation conditions.
- Temperature monitoring records.
- Cold chain qualification procedures.

### 7.4 Shelf Life

Shelf life is included as a descriptive
product characteristic.

The current simulation does not implement
a comprehensive batch-level expiration,
spoilage or first-expiry-first-out framework.

---

## 8. Inventory and Demand Limitations

### 8.1 Independent Inventory Generation

Monthly inventory replenishment is generated
independently of historical shipment receipts.

The shipment and inventory datasets therefore
do not constitute a fully integrated
physical inventory movement ledger.

### 8.2 Inventory Initialization

Disruption scenarios use available inventory
from the latest synthetic inventory period.

The model does not comprehensively represent
inventory held across multiple warehouses,
distribution centers or healthcare facilities.

### 8.3 Safety Stock

Safety stock is represented through a
predefined target number of inventory days.

The target is not optimized using:

- Demand variance.
- Lead time variance.
- Service level requirements.
- Inventory holding costs.
- Shortage cost distributions.
- Replenishment uncertainty.

### 8.4 Demand Assumptions

Scenario demand is derived from baseline
monthly demand, scenario duration and
the selected demand surge.

The model does not comprehensively capture:

- Seasonal pharmaceutical demand.
- Epidemiological changes.
- Demand substitution.
- Price elasticity.
- Regional demand variation.
- Stochastic customer demand.
- Order cancellation behaviour.

### 8.5 Inventory Replenishment Dynamics

The scenario framework does not implement
a fully dynamic inventory replenishment
policy with repeated order cycles.

Its results should be interpreted as
aggregate scenario outcomes rather than
detailed daily inventory trajectories.

---

## 9. Mathematical Risk Model Limitations

### 9.1 Risk Index Status

The Pharmaceutical Supply Chain Vulnerability
Index (PSCVI) is an illustrative composite
risk framework implemented for this project.

It is not an externally validated industry
standard or certified pharmaceutical risk index.

### 9.2 Supplier Risk Weight Assumptions

| Risk Dimension | Weight |
|---|---:|
| Delivery risk | 25% |
| Geographic risk | 20% |
| Compliance risk | 20% |
| Financial risk | 15% |
| Quality risk | 10% |
| Lead time risk | 10% |

### 9.3 Product Risk Weight Assumptions

| Risk Dimension | Weight |
|---|---:|
| Supplier vulnerability | 30% |
| Supplier concentration | 20% |
| Inventory risk | 25% |
| Product criticality | 15% |
| Cold chain risk | 10% |

These weights reflect predefined analytical
design decisions.

They have not been calibrated through
industry expert elicitation, observed
loss data or external empirical studies.

### 9.4 Linear Aggregation

The risk framework uses weighted additive
aggregation.

A general representation is:

$$
R=\sum_{j=1}^{n}w_jr_j
$$

This formulation assumes that risk dimensions
can be combined through compensatory weighting.

A favourable score in one dimension may
partially offset an unfavourable score
in another dimension.

In practice, certain pharmaceutical compliance
or quality failures may require non-compensatory
decision rules.

### 9.5 Risk Normalization

Risk dimensions are transformed to a
common numerical scale.

Normalization boundaries are illustrative
and may affect the relative ranking
of suppliers and products.

Clipping extreme values can reduce the
ability to distinguish observations
outside the selected normalization range.

### 9.6 Risk Classification

| Classification | Score Range |
|---|---|
| Low | 0 to below 25 |
| Moderate | 25 to below 50 |
| High | 50 to below 75 |
| Critical | 75 to 100 |

These thresholds are not derived from
observed pharmaceutical failure probabilities.

A risk score of 70 does not indicate
a 70% probability of disruption.

### 9.7 Risk Interaction

The weighted framework does not explicitly
model all nonlinear interactions between:

- Geographic disruptions.
- Supplier financial distress.
- Regulatory failures.
- Inventory shortages.
- Product criticality.
- Cold chain vulnerabilities.

### 9.8 Enterprise Aggregation

The enterprise vulnerability score is
weighted by product demand value.

Consequently, the aggregate score may
be influenced by relatively high-value
products.

An aggregate Moderate classification
does not exclude severe vulnerabilities
within individual products or suppliers.

---

## 10. Supplier Concentration Limitations

### 10.1 Concentration Measurement

Supplier concentration is evaluated using
the Herfindahl-Hirschman Index.

$$
HHI=\sum_{i=1}^{n}s_i^2
$$

The effective supplier count is:

$$
N_{effective}=\frac{1}{HHI}
$$

### 10.2 Allocation-Based Interpretation

The concentration measure uses contractual
allocation shares.

It does not directly measure:

- Actual delivered procurement shares.
- Upstream manufacturing concentration.
- Supplier ownership relationships.
- Shared production facilities.
- Geographic infrastructure dependencies.
- Supplier substitutability.

### 10.3 Structural Constraints

Because each synthetic product has three
contracted suppliers, the feasible
concentration structure is simplified.

Actual pharmaceutical products may have
one, two or many qualified suppliers.

### 10.4 Concentration and Resilience

Lower concentration does not necessarily
establish greater operational resilience.

Supplier qualification, available capacity,
lead time and regulatory constraints
must also be considered.

---

## 11. Disruption Simulation Limitations

### 11.1 Simulation Classification

The disruption engine is a deterministic
scenario-based analytical model.

It is not a fully calibrated digital twin,
discrete-event simulation or stochastic
supply network optimization system.

### 11.2 Default Scenario Assumptions

| Scenario | Severity | Duration | Demand Surge |
|---|---:|---:|---:|
| India disruption | 60% | 30 days | 5% |
| China disruption | 80% | 45 days | 10% |
| Germany disruption | 50% | 30 days | 0% |
| Global logistics disruption | 35% | 30 days | 10% |
| Global demand surge | 0% | 60 days | 40% |
| Severe global disruption | 70% | 90 days | 25% |

The scenario parameters represent
hypothetical analytical conditions.

They do not represent predictions of
actual geopolitical or logistics events.

### 11.3 Baseline Supply Assumption

Baseline scenario supply is assumed to
equal baseline scenario demand before
disruption and demand surge effects.

This assumption simplifies pre-existing
capacity shortages and supply imbalances.

### 11.4 Disruption Severity

Disruption severity represents a
proportional reduction in affected supply.

The model does not comprehensively capture
the time-dependent progression of a disruption,
including partial shutdowns, gradual recovery
or repeated interruption events.

### 11.5 Mitigation Recovery Assumptions

| Mitigation Component | Illustrative Parameter |
|---|---:|
| Alternative sourcing recovery fraction | 50% |
| Emergency procurement recovery fraction | 60% |
| Alternative sourcing cost premium | 20% |
| Emergency procurement cost premium | 45% |

Recovery quantities remain subject to
the implemented scenario calculation limits.

The parameters are not empirically
estimated from actual procurement events.

### 11.6 Alternative Sourcing

Alternative sourcing is limited by
the simplified unaffected supply structure.

The framework does not comprehensively
model supplier onboarding, manufacturing
qualification or regulatory approval delays.

For globally affected supply, the current
alternative sourcing calculation may
produce no recovery through unaffected
suppliers.

### 11.7 Emergency Procurement

Emergency procurement is represented
through a simplified recovery fraction.

The model does not establish that the
required pharmaceutical quantities would
actually be available for purchase.

### 11.8 Transportation Network

The simulation does not explicitly model:

- Transportation route optimization.
- Port and airport capacity.
- Border crossing delays.
- Multi-modal transportation scheduling.
- Shipping lane availability.
- Vehicle routing.
- Warehouse network capacity.

Synthetic transport mode assignments
are simplified and may not represent
geographically feasible routes.

### 11.9 Uncertainty Quantification

The current scenario engine does not
provide probability distributions or
confidence intervals for disruption outcomes.

The reported results are conditional
on selected input assumptions.

They should not be interpreted as
probabilistic forecasts.

---

## 12. Financial Analysis Limitations

### 12.1 Financial Data Classification

All financial values are synthetic.

The platform does not contain audited
financial statements or actual
pharmaceutical procurement expenditure.

### 12.2 Revenue Exposure

Revenue exposure represents the
illustrative selling value associated
with unfulfilled demand.

$$
RE=Q_fP
$$

Revenue exposure does not necessarily
represent permanently lost revenue.

Actual demand may be deferred,
substituted or fulfilled later.

### 12.3 Lost Contribution Margin

Lost contribution margin is calculated
using the difference between unit selling
price and baseline unit acquisition cost.

$$
LCM=Q_f(P-C)
$$

This is a simplified contribution
margin representation.

It does not incorporate all variable
operating expenses.

### 12.4 Mitigation Expenditure

Mitigation expenditure represents
incremental cost premiums associated
with recovered supply.

The framework does not comprehensively
include:

- Supplier qualification expenses.
- Additional warehousing costs.
- Administrative expenditure.
- Insurance premiums.
- Customs duties.
- Emergency transportation costs.
- Financing expenses.
- Contract termination penalties.

### 12.5 Economic Impact

Total economic impact is calculated as:

$$
EI=LCM+MC
$$

This measure represents modelled
economic consequences under the
implemented assumptions.

It is not an audited accounting loss.

### 12.6 Risk-Adjusted Exposure

Risk-adjusted procurement and demand
values combine financial exposure
with normalized vulnerability scores.

These measures are not:

- Expected monetary losses.
- Value at Risk.
- Expected Shortfall.
- Probability-weighted financial forecasts.
- Insurance loss estimates.

### 12.7 Financial Time Value

The current model does not comprehensively
incorporate discount rates, inflation,
foreign exchange uncertainty or the
time value of money.

---

## 13. Machine Learning Limitations

### 13.1 Synthetic Target Dependence

The machine learning target is generated
through predefined synthetic disruption
probability rules.

The predictive models therefore learn
relationships within the artificial
data-generating environment.

They do not establish the determinants
of actual pharmaceutical shipment disruptions.

### 13.2 Model Coverage

Two candidate models are evaluated:

- Logistic Regression.
- Random Forest.

The project does not establish that
these algorithms are optimal for
real-world pharmaceutical risk prediction.

### 13.3 Recorded Predictive Performance

| Metric | Champion Test Result |
|---|---:|
| Selected model | Logistic Regression |
| Accuracy | 55.60% |
| Precision | 21.58% |
| Recall | 59.21% |
| F1-score | 31.63% |
| ROC-AUC | 0.5891 |
| Average precision | 0.2325 |
| Baseline average precision | 0.1734 |
| Brier score | 0.1412 |

The recorded results indicate modest
predictive discrimination.

### 13.4 False-Positive Burden

The recorded precision indicates that
approximately 21.58% of positive
classifications correspond to observed
synthetic disruptions.

Consequently, approximately 78.42%
of positive classifications do not
correspond to observed disruptions.

This creates a substantial potential
human review burden.

### 13.5 Missed Disruptions

The recorded recall is approximately
59.21%.

Approximately 40.79% of observed
synthetic disruptions are therefore
not identified at the selected
classification threshold.

The model must not be used as the
sole mechanism for disruption detection.

### 13.6 Class Imbalance

Disrupted shipments represent a
minority outcome class.

Overall classification accuracy alone
is insufficient for evaluating
predictive effectiveness.

### 13.7 Probability Calibration

Probability calibration curves and
Brier scores are available.

However, the model has not been
calibrated against actual pharmaceutical
shipment disruption outcomes.

### 13.8 Classification Threshold

The selected threshold is based on
validation F1-score optimization.

It does not incorporate a formally
estimated commercial cost of false
positives and false negatives.

### 13.9 Temporal Generalization

Chronological partitioning reduces
temporal outcome leakage.

It does not establish generalization
to future market conditions, unseen
supplier populations or different
pharmaceutical supply networks.

### 13.10 Feature Correlation

Individual geographic risk variables
and the composite country risk score
contain overlapping information.

This correlation may influence
coefficient interpretation and
permutation feature importance.

### 13.11 Model Explainability

Permutation feature importance provides
global model interpretation.

It does not provide causal explanations
or a complete explanation of every
individual shipment prediction.

SHAP-based local explanations have
not been implemented in the current
documented model.

### 13.12 Model Drift

Production monitoring and automated
model drift detection are not implemented.

Changes in supplier behaviour, disruption
patterns or procurement conditions
could invalidate learned relationships.

---

## 14. Decision Intelligence Limitations

### 14.1 Decision Framework

The strategy ranking framework uses
normalized economic and continuity
performance.

$$
DS=(1-w)ES+wCS
$$

The management preference weight
determines the relative importance
of supply continuity.

### 14.2 Preference Dependence

Strategy rankings may change when
management preferences change.

The highest-ranked strategy is
conditional on the selected weight.

### 14.3 Relative Normalization

Decision scores are normalized
relative to the available strategies
within a selected scenario.

Scores should not be interpreted
as absolute performance probabilities.

A strategy score of 100 does not
establish complete operational
effectiveness.

### 14.4 Alternative Dependence

Adding or removing mitigation
strategies may change normalized
criterion scores and relative rankings.

### 14.5 Continuity Weighting

The continuity component assigns
equal internal weights to shortage
performance and critical product
continuity performance.

This weighting has not been validated
through clinical or organizational
preference studies.

### 14.6 Compensatory Decision Structure

The weighted decision framework
allows strong performance in one
criterion to offset weaker performance
in another.

Actual pharmaceutical procurement
decisions may require mandatory
regulatory, clinical or minimum
service-level constraints.

### 14.7 Optimization Boundary

The platform compares predefined
mitigation alternatives.

It does not solve a comprehensive
mathematical optimization problem
over all feasible procurement decisions.

---

## 15. Database and Data Engineering Limitations

### 15.1 Database Architecture

DuckDB provides a local analytical
database environment.

The project is not designed as a
high-concurrency enterprise
transaction processing system.

### 15.2 Relational Constraints

Nine logical relationships are
validated through analytical controls.

They are not enforced as physical
foreign key constraints in the
documented database implementation.

### 15.3 Data Integration

The platform does not integrate
live enterprise systems such as:

- Enterprise resource planning systems.
- Warehouse management systems.
- Transportation management systems.
- Supplier relationship management systems.
- Pharmaceutical regulatory databases.
- Real-time financial accounting systems.

### 15.4 Data Refresh

Analytical outputs are regenerated
through the documented execution pipeline.

The project does not implement
continuous streaming ingestion or
automated real-time synchronization.

### 15.5 Scalability

The recorded dataset contains
16,092 business records.

Performance at substantially larger
enterprise data volumes has not
been formally benchmarked.

---

## 16. Application and Deployment Limitations

### 16.1 Application Architecture

The Streamlit application provides
an interactive analytical interface.

It is primarily designed for
local demonstration and exploration.

### 16.2 Concurrent Usage

Multi-user concurrency, session
isolation and large-scale deployment
have not been formally load tested.

### 16.3 Authentication and Authorization

Enterprise authentication, role-based
access control and identity management
are outside the current documented scope.

### 16.4 Security Assessment

Formal penetration testing,
production security certification
and comprehensive dependency security
assessment have not been established.

### 16.5 Operational Availability

The project does not provide
production service-level agreements,
automated failover or high-availability
infrastructure.

### 16.6 Browser Compatibility

The application was developed for
modern web browsers.

Comprehensive cross-browser and
mobile-device compatibility testing
has not been established.

### 16.7 Integration Acceptance

Dashboard screenshots have been captured.

Final execution evidence for the
dedicated dashboard integration
validation script remains subject
to verification.

---

## 17. Validation Limitations

### 17.1 Recorded Validation Results

| Validation Layer | Passed Checks |
|---|---:|
| Synthetic data generation | 30 |
| Database construction | 37 |
| Mathematical risk assessment | 20 |
| Disruption simulation | 208 |
| Predictive analytics | 33 |
| Independent automated testing | 115 |
| **Combined recorded checks** | **443** |

### 17.2 Interpretation of Test Results

The recorded successful checks
demonstrate internal consistency
for tested analytical components.

They do not establish:

- External data accuracy.
- Commercial forecasting validity.
- Clinical suitability.
- Complete software correctness.
- Production security.
- Enterprise scalability.
- Regulatory compliance.

### 17.3 Overlapping Validation Coverage

Some pipeline controls and independent
automated tests assess related
analytical relationships.

The combined count of 443 therefore
does not necessarily represent
443 unique validation requirements.

### 17.4 Test Warnings

The recorded independent test run
completed with:

```text
115 passed, 5 warnings in 25.44s
```

The warnings concerned pytest
marker registration.

A warning-free rerun remains
subject to verification.

### 17.5 Code Coverage

Formal line coverage, branch coverage
and mutation testing results have
not been established.

A 100% recorded test pass rate
does not imply 100% code coverage.

### 17.6 External Independence

The separate automated test suite
was developed within the same
portfolio project.

It does not represent certification
by an external auditor or independent
validation organization.

---

## 18. Analytical Risk Register

The following register provides
a qualitative assessment of risks
associated with future operational
interpretation of the platform.

| Risk ID | Risk Description | Indicative Priority | Proposed Control |
|---|---|---|---|
| R01 | Synthetic data misinterpreted as actual observations | High | Prominent synthetic data disclosure |
| R02 | Risk scores interpreted as disruption probabilities | High | Explicit score definitions |
| R03 | Predictive results used for autonomous decisions | High | Mandatory human review |
| R04 | Simulated recovery assumed operationally feasible | High | External capacity validation |
| R05 | Financial exposure interpreted as audited loss | High | Financial measurement disclosure |
| R06 | Geographic scores used for supplier exclusion | High | Contextual and independent supplier assessment |
| R07 | Product criticality interpreted clinically | High | Clinical-use restriction |
| R08 | Decision ranking interpreted as universally optimal | High | Preference and scenario disclosure |
| R09 | Inventory records interpreted as integrated shipment flows | Moderate | Document independent generation |
| R10 | Model performance deteriorates under distribution changes | High | Future drift monitoring |
| R11 | Risk weight assumptions materially change rankings | Moderate | Sensitivity analysis |
| R12 | Dashboard outputs become inconsistent after regeneration | Moderate | Pipeline and integration validation |
| R13 | Generated artifacts are loaded from untrusted sources | High | Trusted local artifact generation |
| R14 | Local application exposed without security controls | High | Deployment security assessment |
| R15 | Successful tests interpreted as production certification | High | Explicit validation boundaries |

The priority classifications are qualitative
analytical judgments.

They are not measured probabilities
or externally validated risk ratings.

---

## 19. Responsible AI Principles

### 19.1 Human Oversight

The platform supports analytical
investigation and human-led
decision-making.

It must not automatically initiate
commercial or clinical actions.

### 19.2 Transparency

Users should be able to understand:

- Data origin.
- Model inputs.
- Mathematical assumptions.
- Risk score construction.
- Prediction performance.
- Decision preference weights.
- Analytical limitations.

### 19.3 Accountability

Any future operational deployment
would require accountable decision
owners, documented approval procedures
and independent domain review.

### 19.4 Fairness

The predictive framework does not
intentionally include protected
demographic attributes.

However, geographic and supplier
characteristics may influence
risk prioritization.

Formal fairness and subgroup
performance assessments have
not been completed.

### 19.5 Proportionality

The level of analytical reliance
should reflect the quality of
available evidence.

Modest predictive performance
and synthetic data dependence
require cautious interpretation.

---

## 20. Permitted and Restricted Uses

### 20.1 Appropriate Uses

The platform is suitable for:

- Professional portfolio demonstration.
- Educational data analytics exercises.
- Mathematical modelling demonstrations.
- Synthetic supply chain experimentation.
- Machine learning methodology exploration.
- Dashboard development demonstrations.
- Software testing demonstrations.
- Research prototype development.
- Analytical architecture evaluation.

### 20.2 Uses Not Supported by Current Validation

The platform should not be relied
upon for:

- Actual pharmaceutical procurement decisions.
- Clinical treatment recommendations.
- Patient-level pharmaceutical allocation.
- Regulatory certification.
- Commercial supplier approval.
- Autonomous shipment cancellation.
- Actual emergency procurement execution.
- Audited financial loss estimation.
- Real-world geopolitical forecasting.
- Production-level pharmaceutical risk management.

These restrictions describe the
current analytical and validation
boundaries of the project.

---

## 21. Proposed Enhancement Roadmap

### Phase 1: Data and Governance

| Enhancement | Expected Benefit |
|---|---|
| External pharmaceutical dataset integration | Improved external relevance |
| Empirical risk indicator development | More defensible vulnerability assessment |
| Supplier capacity data integration | Improved recovery feasibility |
| Integrated shipment and inventory ledger | Improved operational consistency |
| Data provenance management | Stronger analytical traceability |

### Phase 2: Mathematical and Simulation Development

| Enhancement | Expected Benefit |
|---|---|
| Monte Carlo simulation | Uncertainty quantification |
| Global sensitivity analysis | Assumption robustness assessment |
| Multi-echelon supply network modelling | Upstream dependency analysis |
| Capacity-constrained procurement optimization | Feasible mitigation allocation |
| Dynamic inventory simulation | Time-dependent shortage analysis |
| Transportation network optimization | Route-level disruption assessment |

### Phase 3: Predictive Intelligence

| Enhancement | Expected Benefit |
|---|---|
| External temporal validation | Improved generalization assessment |
| Cost-sensitive learning | Operationally relevant classification |
| Probability recalibration | Improved probability reliability |
| Additional classification algorithms | Broader model comparison |
| SHAP-based explanations | Individual prediction interpretation |
| Model drift monitoring | Ongoing predictive governance |
| Human review feedback | Improved decision-support evaluation |

### Phase 4: Enterprise Deployment

| Enhancement | Expected Benefit |
|---|---|
| API development | System interoperability |
| ERP integration | Enterprise data connectivity |
| Role-based access control | Controlled analytical access |
| Automated audit logging | Decision traceability |
| Containerized deployment | Environment portability |
| Automated regression testing | Release quality assurance |
| Performance and load testing | Scalability assessment |
| Security assessment | Reduced deployment risk |

These enhancements are proposed future
development activities.

They are not represented as implemented
capabilities.

---

## 22. Future Production Readiness Requirements

Before operational deployment, the
following requirements should be assessed.

| Requirement | Current Status |
|---|---|
| External data validation | Not completed |
| Pharmaceutical domain expert review | Not established |
| Empirical risk weight calibration | Not completed |
| Supplier capacity validation | Not completed |
| Financial model validation | Not completed |
| Independent predictive validation | Not completed |
| Formal fairness assessment | Not completed |
| Operational scenario stress testing | Not established |
| Security assessment | Not established |
| Enterprise access controls | Not implemented |
| Production monitoring | Not implemented |
| Business continuity procedures | Not established |
| Independent release approval | Not established |

Successful completion of these
requirements would support further
assessment of operational suitability.

It would not automatically establish
regulatory certification.

---

## 23. Final Disclosure

CHENQO PharmaRisk Intelligence demonstrates
an integrated approach to pharmaceutical
supply chain analytics using synthetic data,
mathematical modelling, machine learning,
financial analysis and interactive
decision-support visualization.

The project provides documented analytical
methods, reproducible execution procedures
and recorded internal validation evidence.

Its principal contribution is the
integration of multiple analytical
disciplines within a transparent
and modular research prototype.

The platform does not claim externally
validated predictive accuracy, commercial
optimization, clinical suitability or
enterprise production readiness.

All analytical findings should be
interpreted in accordance with the
assumptions and limitations established
in this document.

---

## 24. Related Documentation

- [Project README](../README.md)
- [Technical Architecture](ARCHITECTURE.md)
- [Analytical Methodology](METHODOLOGY.md)
- [Data Dictionary](DATA_DICTIONARY.md)
- [Machine Learning Model Card](MODEL_CARD.md)
- [Independent Validation Report](VALIDATION_REPORT.md)
- [Application User Guide](USER_GUIDE.md)

---

**CHENQO PharmaRisk Intelligence**

*Turning Data into Tomorrow*

**Developed by Cheki Wangchuk**
