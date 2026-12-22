
# Application User Guide

## CHENQO PharmaRisk Intelligence

**Pharmaceutical Supply Chain Risk Intelligence and Decision Support Platform**

**Author:** Cheki Wangchuk  
**Version:** 1.0.0  
**Application Framework:** Streamlit  
**Database Engine:** DuckDB  
**Data Classification:** Synthetic Demonstration Data  

---

## 1. Introduction

CHENQO PharmaRisk Intelligence is an integrated analytical
application designed to demonstrate pharmaceutical supply chain
risk assessment, operational performance monitoring, disruption
simulation, predictive analytics and strategic decision support.

The application combines relational data engineering,
mathematical risk modelling, supervised machine learning,
financial analysis and interactive visualization within
a unified analytical environment.

This user guide provides instructions for installing,
launching, navigating and interpreting the application.

All analytical results are generated from synthetic data
and are intended for research, education and professional
portfolio demonstration.

---

## 2. Intended Audience

The application is designed for demonstration to:

| User Group | Primary Application |
|---|---|
| Executive leadership | Enterprise performance and risk oversight |
| Supply chain analysts | Procurement and supplier dependency analysis |
| Risk managers | Vulnerability identification and prioritization |
| Procurement professionals | Supplier and mitigation strategy comparison |
| Financial analysts | Economic exposure and mitigation assessment |
| Data scientists | Predictive model evaluation and interpretation |
| Researchers | Mathematical and analytical experimentation |
| Recruiters | Assessment of integrated technical competencies |

These roles represent intended analytical use cases.

The application is not deployed within an actual
pharmaceutical organization.

---

## 3. Application Capabilities

The platform provides six integrated analytical modules.

| Module | Primary Capability |
|---|---|
| Executive Command Center | Enterprise performance monitoring |
| Global Risk Intelligence | Geographic risk and procurement exposure |
| Supplier and Product Intelligence | Supplier and product vulnerability assessment |
| Disruption Scenario Laboratory | Interactive disruption and mitigation simulation |
| Predictive Intelligence | Shipment disruption prediction and prioritization |
| Financial and Decision Intelligence | Economic impact and strategy ranking |

Together, these modules demonstrate descriptive,
diagnostic, predictive and prescriptive analytics.

---

## 4. System Requirements

### 4.1 Recommended Environment

| Component | Recommended Configuration |
|---|---|
| Operating system | Windows 10/11 or compatible environment |
| Python | Version 3.13 |
| Memory | 8 GB RAM or higher |
| Available storage | 1 GB or higher |
| Browser | Modern Chrome, Edge, Firefox or equivalent |
| Development editor | Visual Studio Code |
| Database engine | DuckDB |
| Application framework | Streamlit |
| Internet connection | Required for initial dependency installation |

The project was developed in a Windows-based environment.

The hardware recommendations are practical estimates
rather than formally benchmarked minimum requirements.

### 4.2 Required Software

Install the following software before proceeding:

- Python.
- Git.
- A modern web browser.
- Visual Studio Code or another suitable code editor.

Official resources:

- [Python](https://www.python.org/)
- [Git](https://git-scm.com/)
- [Visual Studio Code](https://code.visualstudio.com/)
- [Streamlit](https://streamlit.io/)
- [DuckDB](https://duckdb.org/)

---

## 5. Project Installation

### 5.1 Obtain the Project

Download or clone the project repository from GitHub.

Open a terminal in the downloaded project directory.

The project root contains:

- app.py
- requirements.txt
- README.md
- scripts/
- analytics/
- models/
- simulation/
- dashboards/
- database/
- data/
- documentation/
- tests/

### 5.2 Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
```

### 5.3 Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation scripts, a temporary
process-level execution policy may be used:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Successful activation normally displays:

```text
(.venv)
```

at the beginning of the terminal prompt.

### 5.4 Install Dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5.5 Verify Dependencies

```powershell
python -m pip check
```

The environment should report no broken requirements.

### 5.6 Verify Python Version

```powershell
python --version
```

The documented development environment uses Python 3.13.

---

## 6. Initialize the Analytical Environment

Generated database and trained model binaries may
not be included in the GitHub repository.

The following scripts reproduce the required
analytical environment.

Execute each script sequentially from the project root.

### 6.1 Generate the Synthetic Dataset

```powershell
python .\scripts\02_generate_pharma_dataset.py
```

This stage generates:

- Country risk data.
- Supplier characteristics.
- Pharmaceutical product information.
- Supply contracts.
- Shipment transactions.
- Monthly inventory records.

Expected dataset:

| Entity | Records |
|---|---:|
| Countries | 12 |
| Suppliers | 120 |
| Products | 60 |
| Supply contracts | 180 |
| Shipments | 15,000 |
| Inventory | 720 |
| **Total** | **16,092** |

The recorded development run passed 30 validation controls.

### 6.2 Build the Analytical Database

```powershell
python .\scripts\03_build_analytical_database.py
```

This stage creates the DuckDB analytical database.

Expected database location:

`database/pharmarisk.duckdb`

The database contains:

- Six business tables.
- Ten analytical SQL views.
- Nine logically validated relationships.

The recorded development run passed 37 validation controls.

### 6.3 Execute Mathematical Risk Assessment

```powershell
python .\scripts\04_execute_risk_assessment.py
```

This stage generates supplier, product and geographic
vulnerability assessments.

The recorded development run passed 20 validation controls.

### 6.4 Execute Disruption Simulation

```powershell
python .\scripts\05_execute_disruption_simulation.py
```

This stage evaluates six default scenarios across
four mitigation strategies.

The recorded development run passed 208 validation controls.

### 6.5 Train Predictive Models

```powershell
python .\scripts\06_train_predictive_models.py
```

This stage develops and evaluates Logistic Regression
and Random Forest classification models.

Generated artifacts are stored in:

`models/trained/`

The recorded development run passed 33 validation controls.

### 6.6 Verify Generated Outputs

```powershell
Get-ChildItem .\data\processed -File
```

```powershell
Get-ChildItem .\models\trained -File
```

```powershell
Get-Item .\database\pharmarisk.duckdb
```

Do not launch the application until all required
analytical stages have completed successfully.

---

## 7. Launch the Application

### 7.1 Start Streamlit

From the project root:

```powershell
python -m streamlit run app.py
```

### 7.2 Open the Application

The application normally becomes available at:

http://localhost:8501

If Streamlit assigns a different port, use the
local URL displayed in the terminal.

### 7.3 Application Lifecycle

Keep the Streamlit terminal running while using
the application.

To stop the application, return to the terminal
and press:

`Ctrl + C`

### 7.4 Restart the Application

```powershell
python -m streamlit run app.py
```

---

## 8. Application Navigation

The sidebar provides navigation between the six
analytical modules.

The application is organized around a progressive
decision-support workflow:

```mermaid
flowchart TD

    A["Executive Command Center"]
    B["Global Risk Intelligence"]
    C["Supplier and Product Intelligence"]
    D["Disruption Scenario Laboratory"]
    E["Predictive Intelligence"]
    F["Financial and Decision Intelligence"]
    G["Human Review and Strategic Assessment"]

    A --> B
    B --> C
    C --> D
    C --> E
    D --> F
    E --> G
    F --> G

    classDef primary fill:#102B40,color:#FFFFFF,stroke:#168B91
    classDef analytical fill:#168B91,color:#FFFFFF,stroke:#102B40

    class A,G primary
    class B,C,D,E,F analytical
```

Users may navigate directly to any analytical module.

The workflow above represents a recommended analytical
sequence rather than a mandatory navigation restriction.

---

## 9. Executive Command Center

![Executive Command Center](../assets/screenshots/01_executive_command_center.png)

### 9.1 Purpose

The Executive Command Center provides a consolidated
overview of enterprise pharmaceutical supply chain
performance and vulnerability.

It is the recommended starting point for new users.

### 9.2 Principal Indicators

| Indicator | Recorded Demonstration Result |
|---|---:|
| Suppliers | 120 |
| Products | 60 |
| Supplier countries | 12 |
| Total shipments | 15,000 |
| Disrupted shipments | 2,706 |
| Disruption rate | 18.04% |
| Observed on-time delivery | 48.93% |
| Average delivery delay | 3.49 days |
| Shipment value | $2.936 billion |
| Shipment fill rate | 97.81% |
| Inventory shortage units | 291,404 |
| Enterprise vulnerability score | 43.76 |

### 9.3 Recommended User Workflow

1. Open the Executive Command Center.
2. Review the enterprise vulnerability score.
3. Examine the principal operational indicators.
4. Compare shipment disruption and delivery performance.
5. Investigate historical shipment trends.
6. Review the distribution of supplier and product risks.
7. Identify analytical areas requiring further investigation.

### 9.4 Interpretation

The recorded enterprise vulnerability score of 43.76
falls within the Moderate risk category.

This aggregate score does not imply that all suppliers
and products have moderate vulnerability.

Individual high-risk products may require additional
review even when enterprise-level risk is moderate.

### 9.5 Business Questions

- What is the overall supply chain risk profile?
- How frequently are shipments disrupted?
- How reliable is historical delivery performance?
- What is the scale of procurement activity?
- Which analytical areas require further investigation?

---

## 10. Global Risk Intelligence

![Global Risk Intelligence](../assets/screenshots/02_global_risk_intelligence.png)

### 10.1 Purpose

The Global Risk Intelligence module investigates
geographic procurement exposure and country-level
supplier vulnerability.

### 10.2 Principal Analytical Dimensions

- Country risk scores.
- Geographic procurement exposure.
- Supplier distribution.
- Country-level shipment performance.
- Average supplier vulnerability.
- Procurement concentration.

### 10.3 Recommended User Workflow

1. Open Global Risk Intelligence.
2. Review the geographic risk visualization.
3. Compare procurement exposure across countries.
4. Identify countries with substantial supplier dependencies.
5. Examine country-level supplier risk.
6. Investigate differences between procurement value and risk.
7. Identify countries for scenario-based analysis.

### 10.4 Interpretation

Country vulnerability scores and procurement exposure
represent different analytical concepts.

A country may have substantial procurement exposure
without having the highest synthetic risk score.

Similarly, a high-risk country may represent only
a small share of total procurement.

Both dimensions should be considered together.

### 10.5 Business Questions

- Where are the principal procurement dependencies?
- Which countries have elevated synthetic risk?
- Is procurement geographically concentrated?
- Which country-specific disruptions should be simulated?

### 10.6 Important Limitation

The geographic risk indicators are synthetic.

They must not be interpreted as current geopolitical
intelligence or actual country risk assessments.

---

## 11. Supplier and Product Intelligence

The Supplier and Product Intelligence module provides
detailed vulnerability assessment at supplier and
pharmaceutical product levels.

### 11.1 Supplier Intelligence

![Supplier Intelligence](../assets/screenshots/03_supplier_intelligence.png)

#### Purpose

Evaluate supplier vulnerability using six
weighted risk dimensions.

| Risk Dimension | Weight |
|---|---:|
| Delivery risk | 25% |
| Geographic risk | 20% |
| Compliance risk | 20% |
| Financial risk | 15% |
| Quality risk | 10% |
| Lead time risk | 10% |

#### Recommended Workflow

1. Review the supplier vulnerability distribution.
2. Identify suppliers classified as High or Critical.
3. Examine supplier-level risk scores.
4. Investigate the primary risk driver.
5. Compare operational performance indicators.
6. Review supplier procurement exposure.
7. Prioritize suppliers for further assessment.

#### Recorded Demonstration Findings

| Indicator | Result |
|---|---:|
| Suppliers assessed | 120 |
| Average supplier risk | 36.99 |
| High or critical risk suppliers | 9 |
| Highest recorded supplier risk | 56.09 |
| Highest-risk supplier identifier | SUP-0092 |

These findings apply only to the generated
synthetic supplier population.

### 11.2 Product Intelligence

![Product Intelligence](../assets/screenshots/04_product_intelligence.png)

#### Purpose

Evaluate product vulnerability using supplier
dependencies, inventory availability, criticality
and cold chain requirements.

| Risk Dimension | Weight |
|---|---:|
| Supplier vulnerability | 30% |
| Supplier concentration | 20% |
| Inventory risk | 25% |
| Product criticality | 15% |
| Cold chain risk | 10% |

#### Recommended Workflow

1. Review the product vulnerability distribution.
2. Identify high-risk pharmaceutical products.
3. Examine criticality and inventory availability.
4. Investigate supplier concentration.
5. Compare inventory coverage against safety stock.
6. Review the primary product risk driver.
7. Identify products requiring contingency assessment.

#### Recorded Demonstration Findings

| Indicator | Result |
|---|---:|
| Products assessed | 60 |
| Average product risk | 45.01 |
| High or critical risk products | 19 |
| Products with insufficient safety stock coverage | 50 |
| Products experiencing stockout | 17 |
| Highest product risk score | 71.14 |
| Highest-risk product identifier | PRD-0045 |

Stockout and safety stock indicators may overlap
depending on the reporting definition.

### 11.3 Risk Classification

| Risk Category | Score Range |
|---|---|
| Low | 0 to below 25 |
| Moderate | 25 to below 50 |
| High | 50 to below 75 |
| Critical | 75 to 100 |

These classifications are based on illustrative
mathematical thresholds.

They are not externally validated risk standards.

### 11.4 Business Questions

- Which suppliers require additional investigation?
- Which products are most vulnerable?
- What factors contribute most strongly to vulnerability?
- Where does supplier concentration create exposure?
- Which products have insufficient inventory coverage?

---

## 12. Disruption Scenario Laboratory

![Disruption Scenario Laboratory](../assets/screenshots/05_disruption_scenario.png)

### 12.1 Purpose

The Disruption Scenario Laboratory provides an
interactive environment for evaluating hypothetical
pharmaceutical supply chain disruptions.

Users can investigate how changes in disruption
severity, duration and demand affect supply
continuity and financial exposure.

### 12.2 Default Scenarios

| Scenario | Severity | Duration | Demand Surge |
|---|---:|---:|---:|
| India disruption | 60% | 30 days | 5% |
| China disruption | 80% | 45 days | 10% |
| Germany disruption | 50% | 30 days | 0% |
| Global logistics disruption | 35% | 30 days | 10% |
| Global demand surge | 0% | 60 days | 40% |
| Severe global disruption | 70% | 90 days | 25% |

### 12.3 Scenario Parameters

| Parameter | Interpretation |
|---|---|
| Affected country | Geographic scope of disruption |
| Disruption severity | Proportion of affected supply lost |
| Duration | Length of the hypothetical disruption |
| Demand surge | Additional demand relative to baseline |
| Mitigation strategy | Assumed response to supply shortages |

The underlying simulation engine validates
parameter ranges before executing a scenario.

### 12.4 Available Mitigation Strategies

| Strategy | Description |
|---|---|
| No Mitigation | Baseline disruption without recovery intervention |
| Alternative Sourcing | Partial recovery through unaffected suppliers |
| Emergency Procurement | Partial recovery through emergency purchasing |
| Combined Response | Alternative sourcing followed by emergency procurement |

### 12.5 Recommended User Workflow

1. Open the Disruption Scenario Laboratory.
2. Select a predefined scenario or configure available parameters.
3. Review the affected geographic scope.
4. Set the disruption severity.
5. Set the disruption duration.
6. Adjust the demand surge assumption.
7. Execute the simulation.
8. Review the operational results.
9. Compare the mitigation strategies.
10. Examine product-level shortages.
11. Investigate financial consequences.

### 12.6 Principal Output Indicators

| Indicator | Interpretation |
|---|---|
| Scenario demand | Total demand during the disruption |
| Supply loss | Modelled reduction in available supply |
| Recovered units | Supply restored through mitigation |
| Final shortage | Demand remaining unfulfilled |
| Fulfilment rate | Percentage of demand fulfilled |
| Revenue exposure | Selling value associated with shortages |
| Mitigation cost | Incremental recovery expenditure |
| Economic impact | Lost contribution margin plus mitigation cost |
| Net mitigation benefit | Improvement relative to no mitigation |

### 12.7 Example Scenario

Consider the predefined China disruption:

| Parameter | Value |
|---|---|
| Affected country | China |
| Severity | 80% |
| Duration | 45 days |
| Demand surge | 10% |

The recorded Combined Response result is:

| Indicator | Result |
|---|---:|
| Fulfilment rate | 97.89% |
| Remaining shortage units | 27,444 |
| Total economic impact | $4,103,831.09 |

These values describe a hypothetical scenario
under the project's mathematical assumptions.

### 12.8 Interpretation

A mitigation strategy may improve supply continuity
while increasing procurement expenditure.

Users should compare both operational and financial
consequences rather than selecting a strategy
based on one indicator alone.

### 12.9 Important Limitation

The simulation does not represent a fully constrained
pharmaceutical supply network.

Supplier recovery capacity, emergency procurement
availability and mitigation premiums are simplified
assumptions.

---

## 13. Predictive Intelligence

![Predictive Intelligence](../assets/screenshots/06_predictive_intelligence.png)

### 13.1 Purpose

The Predictive Intelligence module evaluates
machine learning models for synthetic shipment
disruption classification.

The module also demonstrates risk-based shipment
review prioritization.

### 13.2 Available Models

- Logistic Regression.
- Random Forest.

Logistic Regression is the recorded champion model.

### 13.3 Champion Model Performance

| Metric | Recorded Test Result |
|---|---:|
| Test observations | 2,347 |
| Accuracy | 55.60% |
| Precision | 21.58% |
| Recall | 59.21% |
| F1-score | 31.63% |
| ROC-AUC | 0.5891 |
| Average precision | 0.2325 |
| Brier score | 0.1412 |

### 13.4 Recommended User Workflow

1. Open Predictive Intelligence.
2. Review the champion model performance.
3. Compare the candidate classification models.
4. Examine the ROC curves.
5. Examine the precision-recall curves.
6. Review probability calibration.
7. Investigate permutation feature importance.
8. Examine predicted risk distributions.
9. Review shipment prioritization.
10. Compare alternative human review capacities.

### 13.5 Model Evaluation Interpretation

| Metric | Interpretation |
|---|---|
| Accuracy | Overall classification correctness |
| Precision | Proportion of predicted disruptions that occurred |
| Recall | Proportion of observed disruptions identified |
| F1-score | Balance between precision and recall |
| ROC-AUC | Ranking discrimination across thresholds |
| Average precision | Precision-recall ranking performance |
| Brier score | Mean squared probability prediction error |

The recorded predictive performance is modest.

Users should not interpret the model as a
high-confidence commercial forecasting system.

### 13.6 Predicted Shipment Risk Categories

| Category | Estimated Probability |
|---|---|
| Low | Below 10% |
| Moderate | 10% to below 20% |
| High | 20% to below 35% |
| Critical | 35% and above |

These probability categories are separate from
the mathematical supplier and product risk scores.

### 13.7 Review Capacity Analysis

The application evaluates ranked shipment review
capacities of:

- 1%.
- 5%.
- 10%.
- 20%.
- 30%.

The analysis compares the number of shipments
reviewed, observed disruptions identified,
disruption capture rate and review precision.

### 13.8 Feature Importance

The recorded leading model features include:

| Rank | Feature |
|---:|---|
| 1 | Regulatory risk |
| 2 | Compliance score |
| 3 | On-time delivery rate |
| 4 | Cold chain requirement |
| 5 | Transportation mode |

Feature importance indicates predictive relevance
within the evaluated synthetic model.

It does not establish causal relationships.

### 13.9 Human Oversight

Predicted disruption probabilities should be used
for exploratory review prioritization only.

They should not automatically trigger shipment
cancellation, supplier exclusion or emergency
procurement decisions.

---

## 14. Financial and Decision Intelligence

![Financial Intelligence](../assets/screenshots/07_financial_intelligence.png)

### 14.1 Purpose

The Financial and Decision Intelligence module
investigates the economic consequences of
pharmaceutical supply chain disruptions.

It integrates financial exposure analysis with
multi-criteria mitigation strategy assessment.

### 14.2 Principal Financial Indicators

| Indicator | Interpretation |
|---|---|
| Procurement value | Recorded shipment procurement exposure |
| Disrupted shipment value | Value associated with disrupted shipments |
| Unreceived goods value | Acquisition value of unreceived quantities |
| Revenue exposure | Selling value associated with unfulfilled demand |
| Lost contribution margin | Contribution margin associated with shortages |
| Mitigation expenditure | Incremental recovery cost |
| Total economic impact | Lost contribution margin plus mitigation expenditure |
| Net mitigation benefit | Economic improvement relative to baseline |

Historical procurement exposure and simulated
economic impact should not be treated as
interchangeable financial measures.

### 14.3 Recommended User Workflow

1. Open Financial and Decision Intelligence.
2. Review the financial exposure indicators.
3. Identify products with substantial procurement exposure.
4. Examine disrupted shipment values.
5. Select a disruption scenario.
6. Compare the economic consequences of mitigation strategies.
7. Investigate supply continuity performance.
8. Review the multi-criteria decision matrix.
9. Adjust the management preference weight.
10. Examine changes in strategy ranking.

---

## 15. Multi-Criteria Decision Matrix

![Decision Strategy Matrix](../assets/screenshots/08_decision_strategy_matrix.png)

### 15.1 Purpose

The decision matrix compares mitigation strategies
using economic performance and supply continuity.

The framework allows users to express different
management priorities.

### 15.2 Decision Criteria

| Criterion | Preferred Direction |
|---|---|
| Total economic impact | Lower is preferable |
| Remaining shortage units | Lower is preferable |
| Critical products experiencing shortages | Lower is preferable |

Each criterion is normalized to a score between
0 and 100.

Higher normalized scores indicate better
relative performance within the selected scenario.

### 15.3 Continuity Weight

The management preference slider controls
the relative importance of supply continuity.

| Continuity Weight | Interpretation |
|---|---|
| 0% | Economic performance only |
| 25% | Greater emphasis on economic performance |
| 50% | Equal economic and continuity emphasis |
| 75% | Greater emphasis on supply continuity |
| 100% | Supply continuity only |

The default preference is 50%.

### 15.4 Decision Score

The composite score is calculated as:

$$
DS=(1-w)ES+wCS
$$

Where:

- DS is the composite decision score.
- ES is the normalized economic score.
- CS is the normalized continuity score.
- w is the continuity preference weight.

The continuity score combines shortage performance
and critical product continuity performance
with equal internal weights.

### 15.5 Recommended Workflow

1. Select a disruption scenario.
2. Review all four mitigation strategies.
3. Set continuity weight to 0%.
4. Identify the economically preferred strategy.
5. Increase continuity weight to 50%.
6. Examine the balanced strategy ranking.
7. Increase continuity weight to 100%.
8. Identify the continuity-prioritized strategy.
9. Compare ranking changes.
10. Document the rationale for the selected preference.

### 15.6 Interpretation

The highest-ranked strategy is conditional on:

- The selected disruption scenario.
- Available mitigation alternatives.
- Simulation assumptions.
- Financial estimates.
- Management preference weights.

The decision matrix supports transparent comparison.

It does not establish a universally optimal
procurement strategy.

---

## 16. Practical Analytical Use Cases

### 16.1 Use Case A: Enterprise Risk Review

**Objective:** Identify the principal vulnerability
areas within the synthetic pharmaceutical supply chain.

Recommended sequence:

1. Executive Command Center.
2. Global Risk Intelligence.
3. Supplier Intelligence.
4. Product Intelligence.

Expected analytical outcome:

A prioritized understanding of geographic,
supplier, product and inventory vulnerabilities.

### 16.2 Use Case B: Country-Specific Disruption

**Objective:** Investigate the hypothetical
consequences of a disruption affecting India.

Recommended sequence:

1. Open Global Risk Intelligence.
2. Examine procurement exposure associated with India.
3. Open the Disruption Scenario Laboratory.
4. Select the India disruption scenario.
5. Compare the four mitigation strategies.
6. Review remaining product shortages.
7. Open Financial and Decision Intelligence.
8. Compare economic and continuity performance.

Expected analytical outcome:

An evidence-based comparison of hypothetical
mitigation alternatives.

### 16.3 Use Case C: Critical Product Vulnerability

**Objective:** Investigate a high-risk
pharmaceutical product.

Recommended sequence:

1. Open Product Intelligence.
2. Identify a high-risk product.
3. Examine its supplier vulnerability.
4. Review supplier concentration.
5. Investigate inventory coverage.
6. Examine the primary risk driver.
7. Assess the product under relevant disruption scenarios.

Expected analytical outcome:

A structured understanding of the factors
contributing to product vulnerability.

### 16.4 Use Case D: Limited Shipment Review Capacity

**Objective:** Demonstrate how machine learning
can support limited human review resources.

Recommended sequence:

1. Open Predictive Intelligence.
2. Review champion model performance.
3. Examine shipment disruption probabilities.
4. Review the capacity analysis.
5. Compare disruption capture at different capacities.
6. Consider the associated false-positive review burden.

Expected analytical outcome:

An assessment of the trade-off between review
capacity and disruption identification.

### 16.5 Use Case E: Strategic Mitigation Selection

**Objective:** Compare mitigation alternatives
under different management priorities.

Recommended sequence:

1. Open Financial and Decision Intelligence.
2. Select a severe disruption scenario.
3. Compare economic impact.
4. Review critical product shortages.
5. Adjust the continuity preference slider.
6. Examine changes in strategy ranking.
7. Document the preferred strategy and assumptions.

Expected analytical outcome:

A transparent comparison of financial and
supply continuity trade-offs.

---

## 17. Recommended Executive Demonstration

The following demonstration sequence is designed
for professional portfolio presentations.

| Demonstration Segment | Suggested Duration |
|---|---:|
| Project introduction | 1 minute |
| Executive performance overview | 2 minutes |
| Geographic risk assessment | 1 minute |
| Supplier and product vulnerability | 2 minutes |
| Interactive disruption simulation | 3 minutes |
| Predictive model evaluation | 2 minutes |
| Financial decision matrix | 3 minutes |
| Validation and limitations | 1 minute |
| **Total** | **15 minutes** |

### Key Demonstration Messages

The project demonstrates:

- Relational database engineering.
- Mathematical risk modelling.
- SQL-based analytical aggregation.
- Python-based simulation.
- Financial impact assessment.
- Machine learning development.
- Responsible model interpretation.
- Interactive dashboard development.
- Multi-criteria decision support.
- Automated analytical validation.

The demonstration should clearly distinguish
implemented functionality from future enhancements.

---

## 18. Data Export and Analytical Outputs

The application includes analytical tables and
download functionality where provided.

Users can also access generated CSV and JSON
files directly from the project directories.

### 18.1 Processed Data Directory

`data/processed/`

Principal outputs include:

| Output | Application |
|---|---|
| executive_kpis.csv | Enterprise performance |
| supplier_risk_assessment.csv | Supplier vulnerability |
| product_risk_assessment.csv | Product vulnerability |
| country_risk_assessment.csv | Geographic risk |
| simulation_scenario_summary.csv | Scenario comparison |
| simulation_product_details.csv | Product-level simulation |
| simulation_strategy_comparison.csv | Mitigation assessment |
| simulation_recommendations.csv | Scenario recommendations |
| ml_model_performance.csv | Model evaluation |
| ml_feature_importance.csv | Model interpretation |
| ml_shipment_predictions.csv | Shipment prioritization |
| ml_review_capacity.csv | Review capacity assessment |

### 18.2 Export Interpretation

Exported data should retain:

- The applicable scenario context.
- Measurement units.
- Risk classification definitions.
- Relevant modelling assumptions.
- Synthetic data disclosure.

Exported results should not be represented
as actual pharmaceutical company records.

---

## 19. Application Refresh and Data Updates

### 19.1 Refresh Application Data

Use the application refresh control when available
to clear cached analytical data and reload outputs.

Alternatively, stop and restart Streamlit.

### 19.2 Regenerate the Analytical Environment

When modifying the synthetic data generator,
rebuild dependent analytical components in order.

```powershell
python .\scripts\02_generate_pharma_dataset.py
python .\scripts\03_build_analytical_database.py
python .\scripts\04_execute_risk_assessment.py
python .\scripts\05_execute_disruption_simulation.py
python .\scripts\06_train_predictive_models.py
```

Stop the running Streamlit application before
rebuilding the analytical database.

This reduces the possibility of file access conflicts.

### 19.3 Verify After Regeneration

```powershell
python -m pytest tests -v --tb=short
```

Then execute:

```powershell
python .\scripts\07_validate_dashboard_integration.py
```

Review all validation results before restarting
the application.

---

## 20. Troubleshooting

### 20.1 Python Command Not Recognized

Possible cause:

Python is not installed or is unavailable
through the terminal environment.

Recommended action:

```powershell
python --version
```

If unavailable, verify the Python installation
and environment configuration.

### 20.2 ModuleNotFoundError

Possible cause:

The virtual environment is inactive or
required dependencies are missing.

Recommended action:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run project scripts from the project root.

### 20.3 Missing Database File

Possible cause:

The analytical database construction
stage has not been executed.

Recommended action:

```powershell
python .\scripts\02_generate_pharma_dataset.py
python .\scripts\03_build_analytical_database.py
```

Rebuild dependent analytical outputs afterward.

### 20.4 Missing Processed Data

Possible cause:

One or more analytical pipeline stages
have not completed.

Recommended action:

Execute the analytical initialization
sequence described in Section 6.

### 20.5 Missing Model Artifacts

Possible cause:

The trained model binaries have not
been generated locally.

Recommended action:

```powershell
python .\scripts\06_train_predictive_models.py
```

### 20.6 Streamlit Port Already in Use

Possible cause:

Another application is using port 8501.

Recommended action:

```powershell
python -m streamlit run app.py --server.port 8502
```

Open:

http://localhost:8502

### 20.7 Dashboard Displays Outdated Results

Possible cause:

Previously cached analytical outputs.

Recommended action:

- Use the application refresh control.
- Refresh the browser.
- Restart the Streamlit application if necessary.

### 20.8 Database Access Conflict

Possible cause:

Another process is accessing the database
while the analytical database is being rebuilt.

Recommended action:

Stop the Streamlit application and close
other database connections before rebuilding.

### 20.9 PowerShell Execution Policy Error

Recommended action:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the virtual environment.

This configuration applies to the current
PowerShell process.

### 20.10 VS Code Automatic Activation Error

Possible cause:

VS Code appends the virtual environment
activation command while another command
is being entered.

Recommended action:

1. Wait for automatic environment activation.
2. Confirm that the terminal displays `(.venv)`.
3. Re-enter the intended command separately.

### 20.11 Pytest Import Error

Do not execute individual test files directly
as ordinary Python scripts.

Run the tests from the project root:

```powershell
python -m pytest tests -v --tb=short
```

### 20.12 Dashboard Fails to Render

Recommended action:

Check the terminal traceback and verify:

- Required dependencies.
- Required analytical files.
- Database availability.
- Python module imports.
- Application configuration.

Execute the integration validation script:

```powershell
python .\scripts\07_validate_dashboard_integration.py
```

Investigate any failed controls before claiming
successful application integration.

---

## 21. Application Validation

### 21.1 Independent Automated Tests

```powershell
python -m pytest tests -v --tb=short
```

The recorded development execution completed with:

```text
115 passed, 5 warnings in 25.44s
```

The recorded warnings concerned pytest marker
registration.

### 21.2 Analytical Pipeline Validation

| Component | Recorded Passed Controls |
|---|---:|
| Data generation | 30 |
| Database construction | 37 |
| Mathematical risk assessment | 20 |
| Disruption simulation | 208 |
| Predictive analytics | 33 |
| **Total** | **328** |

### 21.3 Consolidated Evidence

The project records 443 successful checks
across the analytical pipeline and independent
automated test suite.

Some checks may overlap in coverage.

Final dashboard integration acceptance and
warning-free execution should be verified
separately.

For additional information:

[Independent Validation Report](VALIDATION_REPORT.md)

---

## 22. Responsible Application Usage

### 22.1 Synthetic Data Disclosure

All source records are generated for
analytical demonstration.

The application does not provide actual
pharmaceutical market intelligence.

### 22.2 Human Decision Authority

The application is designed to demonstrate
decision support rather than autonomous
decision-making.

All recommendations require appropriate
human interpretation.

### 22.3 Prohibited Operational Interpretation

The application must not be treated as
validated software for:

- Clinical decisions.
- Patient treatment.
- Regulatory certification.
- Actual supplier approval.
- Autonomous procurement.
- Commercial financial forecasting.
- Emergency pharmaceutical allocation.

### 22.4 Financial Interpretation

Simulated economic impact represents
modelled contribution margin losses and
incremental mitigation costs.

It does not represent audited financial
losses or actual accounting results.

### 22.5 Predictive Interpretation

Machine learning probabilities describe
the evaluated synthetic environment.

They are not validated real-world
shipment disruption forecasts.

---

## 23. Frequently Asked Questions

### Is this a real pharmaceutical company dataset?

No. All records are synthetically generated
for analytical demonstration.

### Does the application require a paid database server?

No. The analytical database uses DuckDB
within the local project environment.

### Does the application require an API key?

The documented local analytical workflow
does not require an external API key.

### Can the analytical outputs be reproduced?

Yes. The source generation and analytical
scripts are provided with controlled random
seeds and documented dependencies.

Minor numerical differences may occur across
software versions or execution environments.

### Why are the database and model files missing?

Generated database and model binaries may
be excluded from version control.

Execute the initialization pipeline to
reproduce them locally.

### Can users modify disruption assumptions?

Yes. The Disruption Scenario Laboratory
provides interactive scenario configuration
within the implemented parameter limits.

### Is the machine learning model highly accurate?

No. The recorded ROC-AUC of approximately
0.5891 indicates modest predictive discrimination.

The model is intended for exploratory
prioritization and methodological demonstration.

### Is the highest-ranked mitigation strategy always best?

No. Rankings depend on scenario assumptions,
available alternatives and management preferences.

### Is the application production-ready?

Production readiness has not been established.

External validation, security assessment,
operational testing and domain-specific
governance would be required.

---

## 24. Glossary

| Term | Definition |
|---|---|
| PSCVI | Pharmaceutical Supply Chain Vulnerability Index |
| HHI | Herfindahl-Hirschman Index |
| KPI | Key Performance Indicator |
| ROC-AUC | Area under the receiver operating characteristic curve |
| Average precision | Summary of precision-recall ranking performance |
| Brier score | Mean squared probability prediction error |
| Cold chain | Temperature-controlled storage and transportation |
| Safety stock | Target inventory buffer against uncertainty |
| Stockout | Absence of available closing inventory |
| Supplier concentration | Dependence on a limited supplier population |
| Disruption severity | Modelled proportion of affected supply lost |
| Mitigation | Action intended to reduce disruption consequences |
| Contribution margin | Selling price less baseline unit acquisition cost in this model |
| Economic impact | Modelled lost contribution margin plus mitigation cost |
| Decision score | Weighted relative strategy performance |
| Synthetic data | Artificially generated demonstration records |
| Temporal leakage | Use of information unavailable at the relevant historical prediction point |

---

## 25. Additional Documentation

| Document | Purpose |
|---|---|
| [Project README](../README.md) | Project overview and installation |
| [Technical Architecture](ARCHITECTURE.md) | System design and analytical architecture |
| [Analytical Methodology](METHODOLOGY.md) | Mathematical and statistical methods |
| [Data Dictionary](DATA_DICTIONARY.md) | Source and derived variable definitions |
| [Machine Learning Model Card](MODEL_CARD.md) | Predictive model governance |
| [Validation Report](VALIDATION_REPORT.md) | Analytical quality assurance |
| [Project Limitations](LIMITATIONS.md) | Assumptions and operational restrictions |

---

## 26. Project Maintenance

Future development may include:

- Integration of externally validated datasets.
- Supplier capacity constraints.
- Multi-echelon supply network modelling.
- Additional predictive algorithms.
- Probabilistic disruption simulation.
- Advanced optimization methods.
- Automated monitoring.
- Enhanced reporting.
- Cloud deployment.
- Additional security and governance controls.

These are potential enhancements rather than
completed application capabilities.

---

## 27. Final User Guidance

CHENQO PharmaRisk Intelligence demonstrates
how data engineering, mathematical modelling,
machine learning, financial analytics and
interactive visualization can be integrated
within a unified decision-support platform.

Users are encouraged to explore the application,
reproduce its analytical results and critically
evaluate its assumptions.

All findings must be interpreted within the
limitations of the synthetic demonstration
environment.

---

**CHENQO PharmaRisk Intelligence**

*Turning Data into Tomorrow*

**Developed by Cheki Wangchuk**
