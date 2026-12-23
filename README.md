<div align="center">

# CHENQO PharmaRisk Intelligence

### Pharmaceutical Supply Chain Risk Intelligence & Decision Support Platform

**Turning Data into Tomorrow**

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_Application-168B91?style=for-the-badge)](https://chenqo-pharmarisk-intelligence.onrender.com/)

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-Analytics-FFF000?logo=duckdb&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75)
![Tests](https://img.shields.io/badge/Tests-115%20Passed-brightgreen)
![Data](https://img.shields.io/badge/Data-Synthetic-blue)
![Version](https://img.shields.io/badge/Version-1.0.0-168B91)
![CI](https://github.com/wangchukc23/CHENQO-PharmaRisk-Intelligence/actions/workflows/ci.yml/badge.svg)

**Business Analytics | Supply Chain Intelligence | Mathematical Modelling | Machine Learning | Financial Decision Support**

[Overview](#project-overview) •
[Dashboard](#interactive-dashboard) •
[Architecture](#system-architecture) •
[Findings](#key-analytical-findings) •
[Installation](#installation-and-execution) •
[Validation](#testing-and-validation)

</div>

---

## Project Overview

CHENQO PharmaRisk Intelligence is an end-to-end analytical decision-support platform designed to investigate pharmaceutical supply chain vulnerabilities, assess supplier and geographic exposure, simulate operational disruptions, estimate financial consequences, and support evidence-informed mitigation decisions.

The platform integrates relational data engineering, SQL-based analytics, mathematical risk assessment, scenario simulation, interpretable machine learning, and interactive business intelligence within a unified analytical environment.

Developed as an independent research and professional portfolio project, it demonstrates how multidisciplinary analytical techniques can be combined to address complex business continuity and supply chain resilience challenges.

> **Data disclosure:** This project uses a reproducible synthetic pharmaceutical supply chain dataset. All organizations, transactions, risk indicators, and financial outcomes are illustrative. Results should not be interpreted as observations of actual pharmaceutical companies or validated operational forecasts.

---

## Business Problem

Pharmaceutical supply chains operate across geographically distributed supplier networks and are exposed to operational, geopolitical, regulatory, financial, and logistical uncertainties.

Traditional reporting systems often describe historical performance without adequately connecting supplier vulnerability, inventory availability, disruption exposure, and financial consequences.

This project addresses the following business questions:

- Which suppliers and pharmaceutical products exhibit the greatest vulnerability?
- How concentrated is procurement across suppliers and countries?
- Which products face elevated inventory and supply continuity risks?
- How could geographic disruptions affect product availability?
- What are the potential financial consequences of supply interruptions?
- Which mitigation strategies provide the strongest balance between cost and continuity?
- Can machine learning assist in prioritizing potentially disrupted shipments?
- How can analytical findings be translated into transparent management decisions?

---

## Project at a Glance

| Analytical Dimension | Project Scale |
|---|---:|
| Synthetic business records | 16,092 |
| Pharmaceutical suppliers | 120 |
| Pharmaceutical products | 60 |
| Supplier countries | 12 |
| Supply contracts | 180 |
| Historical shipment records | 15,000 |
| Monthly inventory records | 720 |
| Relational database tables | 6 |
| Analytical SQL views | 10 |
| Disruption scenarios | 6 |
| Mitigation strategies | 4 |
| Scenario-strategy combinations | 24 |
| Machine learning models | 2 |
| Interactive dashboard modules | 6 |
| Analytical pipeline validation checks | 328 |
| Independent automated tests passed | 115 |

---

## Interactive Dashboard

### 01. Executive Command Center

Provides a consolidated view of pharmaceutical supply chain performance, enterprise vulnerability, procurement exposure, shipment disruptions, and inventory availability.

![Executive Command Center](assets/screenshots/01_executive_command_center.png)

**Key capabilities**

- Enterprise vulnerability assessment
- Procurement and logistics KPIs
- Shipment performance monitoring
- Supplier and product risk distributions
- Inventory shortage analysis
- Management recommendations

---

### 02. Global Risk Intelligence

Examines geographic procurement exposure, country-level vulnerability, regional dependencies, and supply concentration.

![Global Risk Intelligence](assets/screenshots/02_global_risk_intelligence.png)

**Key capabilities**

- Interactive geographic risk visualization
- Country-level procurement exposure
- Regional risk comparisons
- Geographic concentration assessment
- Country risk prioritization

---

### 03. Supplier and Product Intelligence

Evaluates individual suppliers and pharmaceutical products through multidimensional mathematical risk assessment.

#### Supplier Intelligence

![Supplier Intelligence](assets/screenshots/03_supplier_intelligence.png)

- Supplier vulnerability rankings
- Delivery and quality performance
- Financial and regulatory risk assessment
- Risk-driver decomposition
- Supplier-level mitigation recommendations

#### Product Intelligence

![Product Intelligence](assets/screenshots/04_product_intelligence.png)

- Product vulnerability rankings
- Supplier concentration assessment
- Inventory and safety stock exposure
- Product criticality analysis
- Supply continuity recommendations

---

### 04. Disruption Scenario Laboratory

An interactive simulation environment for investigating potential pharmaceutical supply disruptions under configurable assumptions.

![Disruption Scenario Laboratory](assets/screenshots/05_disruption_scenario.png)

**Scenario parameters**

- Affected country or global disruption
- Disruption severity
- Disruption duration
- Demand surge
- Mitigation strategy

**Mitigation alternatives**

1. No Mitigation
2. Alternative Sourcing
3. Emergency Procurement
4. Combined Response

The simulation estimates product shortages, recovery volumes, fulfilment rates, revenue exposure, contribution margin losses, mitigation costs, and total economic impact.

---

### 05. Predictive Intelligence

Applies machine learning to synthetic shipment data to investigate disruption prediction and risk-based review prioritization.

![Predictive Intelligence](assets/screenshots/06_predictive_intelligence.png)

**Analytical capabilities**

- Logistic Regression
- Random Forest classification
- Chronological training, validation, and testing
- Validation-based classification threshold selection
- ROC and precision-recall analysis
- Probability calibration assessment
- Permutation feature importance
- Risk-based shipment prioritization
- Review capacity analysis

---

### 06. Financial and Decision Intelligence

Connects operational vulnerabilities with financial exposure and structured mitigation strategy evaluation.

![Financial Intelligence](assets/screenshots/07_financial_intelligence.png)

**Key capabilities**

- Procurement value analysis
- Disrupted shipment exposure
- Unreceived goods valuation
- Freight expenditure analysis
- Scenario-based economic impact
- Mitigation cost-benefit comparisons

#### Decision Strategy Matrix

![Decision Strategy Matrix](assets/screenshots/08_decision_strategy_matrix.png)

The decision matrix enables users to adjust the relative importance of economic performance and supply continuity when comparing mitigation strategies.

---

## System Architecture

```mermaid
flowchart TD

    A["Synthetic Data Generation"] --> B["Data Quality Validation"]
    B --> C["DuckDB Analytical Database"]
    C --> D["SQL Analytical Views"]

    D --> E["Descriptive Business Analytics"]
    D --> F["Mathematical Risk Engine"]
    D --> G["Disruption Simulation Engine"]
    D --> H["Machine Learning Engine"]

    F --> I["Supplier and Product Risk Assessment"]
    G --> J["Operational and Financial Impact"]
    H --> K["Shipment Risk Predictions"]

    E --> L["Streamlit Intelligence Platform"]
    I --> L
    J --> L
    K --> L

    L --> M["Executive Decision Support"]

    N["Automated Validation and Testing"] -.-> C
    N -.-> F
    N -.-> G
    N -.-> H
    N -.-> L
```

The architecture separates data engineering, analytical computation, predictive modelling, simulation, and visualization into modular components.

### Detailed Technical Architecture

Explore the complete technical architecture of CHENQO PharmaRisk Intelligence, including eight system and analytical workflow diagrams covering data engineering, mathematical risk assessment, disruption simulation, machine learning, strategic decision intelligence and independent validation.

[View Complete Technical Architecture Documentation](documentation/ARCHITECTURE.md)

---

## Technical Documentation

- [Architecture](documentation/ARCHITECTURE.md)
- [Methodology](documentation/METHODOLOGY.md)
- [Data Dictionary](documentation/DATA_DICTIONARY.md)
- [Model Card](documentation/MODEL_CARD.md)
- [Validation Report](documentation/VALIDATION_REPORT.md)
- [User Guide](documentation/USER_GUIDE.md)
- [Limitations](documentation/LIMITATIONS.md)
- [Dataset documentation](data/README.md)

## Analytical Methodology
### 1. Data Engineering and SQL Analytics

The synthetic dataset consists of six interconnected relational entities:

| Entity | Records |
|---|---:|
| Countries | 12 |
| Suppliers | 120 |
| Products | 60 |
| Supply Contracts | 180 |
| Shipments | 15,000 |
| Inventory | 720 |
| **Total** | **16,092** |

The data engineering pipeline includes:

- Reproducible synthetic data generation
- Schema and data type validation
- Primary and foreign key consistency checks
- Contract allocation reconciliation
- Shipment quantity reconciliation
- Inventory balance verification
- Relational database construction
- Analytical SQL view development

### 2. Mathematical Risk Assessment

The project introduces an illustrative Pharmaceutical Supply Chain Vulnerability Index (PSCVI), combining multiple normalized risk dimensions through weighted aggregation.

#### Supplier Risk Model

| Risk Dimension | Weight |
|---|---:|
| Delivery risk | 25% |
| Geographic risk | 20% |
| Compliance risk | 20% |
| Financial risk | 15% |
| Quality risk | 10% |
| Lead time risk | 10% |
| **Total** | **100%** |

The supplier vulnerability score is calculated as:

$$
SR_i = \sum_{j=1}^{6} w_j r_{ij}
$$

Where:

- $SR_i$ represents the vulnerability score of supplier $i$.
- $w_j$ represents the assigned risk dimension weight.
- $r_{ij}$ represents the normalized risk dimension score.

#### Product Risk Model

| Risk Dimension | Weight |
|---|---:|
| Supplier vulnerability | 30% |
| Supplier concentration | 20% |
| Inventory risk | 25% |
| Product criticality | 15% |
| Cold chain requirement | 10% |
| **Total** | **100%** |

#### Risk Classification

| Risk Score | Classification |
|---|---|
| 0 to below 25 | Low |
| 25 to below 50 | Moderate |
| 50 to below 75 | High |
| 75 to 100 | Critical |

The risk weights and classification thresholds are illustrative modelling assumptions rather than externally validated industry standards.

### 3. Supply Concentration Analysis

Supplier concentration is assessed using the Herfindahl-Hirschman Index:

$$
HHI = \sum_{i=1}^{n}s_i^2
$$

Where $s_i$ represents the allocation share of supplier $i$.

The effective number of suppliers is calculated as:

$$
N_{effective} = \frac{1}{HHI}
$$

This provides an interpretable measure of supplier diversification.

### 4. Disruption and Financial Simulation

The scenario engine evaluates supply interruptions by combining:

- Contract allocation exposure
- Disruption severity and duration
- Demand changes
- Available inventory
- Alternative sourcing assumptions
- Emergency procurement assumptions

Total economic impact is calculated as:

$$
EI = LCM + MC
$$

Where:

- $EI$ represents total economic impact.
- $LCM$ represents lost contribution margin.
- $MC$ represents incremental mitigation costs.

The simulation compares operational continuity and economic performance across alternative mitigation strategies.

### 5. Predictive Analytics

Two supervised classification models are evaluated:

- Logistic Regression
- Random Forest

Model development uses chronological data partitioning to preserve temporal ordering and excludes training or validation observations whose outcomes were not available before the relevant partition boundary.

The champion model is selected using validation average precision, with ROC-AUC used as a secondary ranking criterion.

Permutation feature importance is used to investigate the contribution of input variables to predictive performance.

### 6. Multi-Criteria Decision Support

Mitigation strategies are evaluated through a configurable weighted decision model:

$$
DS = (1-w)ES + wCS
$$

Where:

- $DS$ represents the composite decision score.
- $ES$ represents the normalized economic performance score.
- $CS$ represents the normalized supply continuity score.
- $w$ represents the user-selected continuity preference.

This approach supports transparent comparison of modelled strategies rather than claiming a universally optimal operational decision.

---

## Key Analytical Findings

### Enterprise Supply Chain Performance

| Indicator | Synthetic Result |
|---|---:|
| Total procurement value | $2.94 billion |
| Total freight expenditure | $52.20 million |
| Total shipments | 15,000 |
| Disrupted shipments | 2,706 |
| Shipment disruption rate | 18.04% |
| On-time delivery rate | 48.93% |
| Average shipment delay | 3.49 days |
| Shipment fill rate | 97.81% |
| Inventory shortage units | 291,404 |
| Enterprise vulnerability score | 43.76 / 100 |
| Enterprise risk classification | Moderate |

### Supplier and Product Vulnerability

| Indicator | Result |
|---|---:|
| Average supplier vulnerability | 36.99 |
| Average product vulnerability | 45.01 |
| High or critical risk suppliers | 9 |
| High or critical risk products | 19 |
| Products below safety stock | 50 |
| Products with stockouts | 17 |

The synthetic results illustrate how an enterprise-level moderate risk classification can coexist with significant product-level and supplier-level vulnerabilities.

### Disruption Scenario Analysis

The simulation evaluates six disruption scenarios across four mitigation strategies.

| Scenario | Selected Strategy | Fulfilment | Economic Impact |
|---|---|---:|---:|
| India disruption | Combined Response | 97.43% | $2.51M |
| China disruption | Combined Response | 97.89% | $4.10M |
| Germany disruption | Combined Response | 99.59% | $0.39M |
| Global logistics disruption | Emergency Procurement | 93.03% | $6.78M |
| Global demand surge | Emergency Procurement | 93.68% | $16.56M |
| Severe global disruption | Emergency Procurement | 74.29% | $90.23M |

Under the severe global disruption scenario, the estimated economic impact without mitigation reaches approximately $127.85 million.

The emergency procurement strategy reduces the modelled economic impact to approximately $90.23 million, representing a reduction of approximately $37.62 million under the specified assumptions.

These outcomes are simulated estimates, not realized commercial savings.

### Machine Learning Performance

The Logistic Regression model was selected as the champion model.

| Evaluation Metric | Held-Out Test Result |
|---|---:|
| Test observations | 2,347 |
| Accuracy | 55.60% |
| Precision | 21.58% |
| Recall | 59.21% |
| F1-score | 31.63% |
| ROC-AUC | 0.5891 |
| Average Precision | 0.2325 |
| Baseline Average Precision | 0.1734 |

The model demonstrates modest predictive discrimination and improvement over the prevalence-based average precision baseline.

Its predictive performance is insufficient to justify autonomous operational decisions. The model is presented as an exploratory risk-prioritization component requiring further development and external validation.

---

## Management Recommendations

Based on the illustrative analytical findings, the platform supports consideration of the following actions:

| Priority | Recommended Action |
|---|---|
| High | Review vulnerable pharmaceutical products and stockout exposure |
| High | Investigate supplier delivery and compliance weaknesses |
| High | Evaluate contingency sourcing for concentrated products |
| High | Develop emergency procurement response plans |
| Medium | Review safety stock assumptions for essential products |
| Medium | Monitor geographic procurement concentration |
| Medium | Use predictive scores to support human-led shipment review |
| Continuous | Reassess risk assumptions and mitigation costs |

These recommendations demonstrate the decision-support workflow and should not be interpreted as operational advice for an actual pharmaceutical organization.

---

## Executive Reports and Analytical Deliverables

| Deliverable | Description |
|---|---|
| [Executive report (Markdown)](reports/executive/EXECUTIVE_REPORT.md) | Findings and management recommendations |
| [Executive report (PDF)](reports/executive/CHENQO_Executive_Report.pdf) | 31-page report |
| [Executive workbook (Excel)](reports/executive/CHENQO_Executive_Report.xlsx) | 25 worksheets and 21 evidence tables |

The three report formats passed 391 recorded technical validation controls. All findings use synthetic demonstration data.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Analytical computation and application development |
| Pandas | Data manipulation and analytical transformations |
| NumPy | Numerical computation and mathematical modelling |
| DuckDB | Relational analytical database |
| SQL | Data integration and analytical views |
| Scikit-learn | Machine learning and model evaluation |
| SciPy | Scientific computing |
| Plotly | Interactive analytical visualization |
| Streamlit | Business intelligence application |
| Pytest | Automated software validation |
| PowerShell | Development and execution automation |
| Git and GitHub | Version control and project publication |
| Mermaid | System architecture documentation |

---

## Repository Structure

```text
CHENQO_PharmaRisk/
│
├── .github/
│   └── workflows/
├── .streamlit/
│   └── config.toml
├── analytics/
│   └── risk_engine.py
├── assets/
│   ├── branding/
│   ├── diagrams/
│   ├── screenshots/
│   └── styles/
├── config/
├── dashboards/
│   ├── common.py
│   ├── executive.py
│   ├── global_risk.py
│   ├── supplier.py
│   ├── scenario.py
│   ├── predictive.py
│   └── financial.py
├── data/
│   ├── raw/
│   └── processed/
├── database/
│   └── analytical_views.sql
├── documentation/
├── models/
│   └── predictive_engine.py
├── reports/
├── scripts/
├── simulation/
│   └── disruption_engine.py
├── tests/
├── app.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

Generated database files, trained model binaries, virtual environments, and temporary validation archives are excluded from version control.

---

## Installation and Execution

### Prerequisites

- Python 3.13
- Git
- Windows PowerShell or an equivalent terminal

### Step 1: Obtain the repository

Download or clone this repository and open the project directory in your preferred development environment.

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Step 4: Reproduce the analytical pipeline

Execute the scripts sequentially from the project root:

```bash
python scripts/02_generate_pharma_dataset.py
python scripts/03_build_analytical_database.py
python scripts/04_execute_risk_assessment.py
python scripts/05_execute_disruption_simulation.py
python scripts/06_train_predictive_models.py
```

These scripts generate the synthetic datasets, construct the analytical database, execute the risk assessment, evaluate disruption scenarios, and train predictive models.

### Step 5: Run the automated tests

```bash
python -m pytest tests -v --tb=short
```

### Step 6: Launch the dashboard

```bash
python -m streamlit run app.py
```

Open the local application:

```text
http://localhost:8501
```

---

## Testing and Validation

The project incorporates two complementary validation layers.

### Analytical Pipeline Validation

| Pipeline Component | Passed Controls |
|---|---:|
| Synthetic data generation | 30 |
| Database construction | 37 |
| Risk assessment | 20 |
| Disruption simulation | 208 |
| Predictive analytics | 33 |
| **Total** | **328** |

### Independent Automated Testing

| Test Category | Passed Tests |
|---|---:|
| Data and database integrity | 37 |
| Risk assessment | 24 |
| Disruption simulation | 19 |
| Predictive analytics | 18 |
| Financial decision intelligence | 17 |
| **Total** | **115** |

The recorded independent test execution completed with:

```text
115 passed in 15.50s
```

The latest regression test reported zero failures and no warnings.

Across both validation layers, 443 checks passed. These checks may overlap in coverage and should not be interpreted as 443 unique tests.

The validation results establish internal computational consistency for the tested components. They do not establish external predictive validity, clinical suitability, or production readiness.

---

## Project Limitations

- The dataset is entirely synthetic.
- Risk weights and classification thresholds are illustrative.
- Supplier recovery and emergency procurement assumptions are simplified.
- Inventory generation is not directly integrated with historical shipment receipts.
- Alternative sourcing does not represent a fully capacity-constrained supplier network.
- Predictive models demonstrate modest discrimination.
- Permutation feature importance does not establish causal relationships.
- Financial estimates depend on predefined scenario assumptions.
- External pharmaceutical supply chain validation has not been conducted.
- Production deployment would require additional security, governance, and operational testing.

---

## Future Development

Potential extensions include:

- Integration with publicly available pharmaceutical supply chain datasets
- Capacity-constrained supplier allocation optimization
- Multi-echelon supply chain network modelling
- Monte Carlo uncertainty analysis
- Reinforcement learning for adaptive sourcing decisions
- Advanced explainable AI techniques
- Real-time disruption monitoring
- Automated data pipeline orchestration
- External model validation and calibration
- Cloud deployment and operational monitoring

---

## Professional Competencies Demonstrated

This project demonstrates applied capabilities across:

**Business Analytics**

KPI development, business performance assessment, executive reporting, risk prioritization, and decision support.

**Data Engineering**

Relational database design, data quality assurance, SQL analytics, reproducible data pipelines, and data integration.

**Mathematical and Statistical Modelling**

Weighted risk indices, concentration measures, scenario simulation, financial impact estimation, and multi-criteria decision analysis.

**Machine Learning**

Classification modelling, chronological validation, threshold selection, performance evaluation, model interpretation, and risk-based prioritization.

**Software Engineering**

Modular application architecture, reusable analytical components, automated testing, reproducibility, and technical documentation.

**Business Intelligence**

Interactive dashboard development, geographic visualization, executive communication, and analytical storytelling.

---

## Copyright and Usage

Copyright © 2026 Cheki Wangchuk. All rights reserved in the author’s original contributions. No open-source license is granted by this notice. Third-party dependencies retain their respective licenses; applicable law and GitHub terms remain unaffected.

## Author

### Cheki Wangchuk

**Independent Researcher | Business Analytics | Applied Mathematics | Data Science**

Master of Science in Business Analytics  
Bachelor of Science in Mathematics

Research and professional interests include:

- Pharmaceutical supply chain resilience
- Explainable artificial intelligence
- Mathematical decision modelling
- Predictive business analytics
- Enterprise risk intelligence
- Data-driven decision support

---

<div align="center">

## CHENQO

**Turning Data into Tomorrow**

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_Application-168B91?style=for-the-badge)](https://chenqo-pharmarisk-intelligence.onrender.com/)

Transforming data into actionable intelligence through mathematics, analytics, and technology.

</div>
