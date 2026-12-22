# CHENQO PharmaRisk Intelligence

## Technical Architecture Documentation

**Author:** Cheki Wangchuk

**Project version:** 1.0.0

**Classification:** Independent portfolio project

**Data classification:** Synthetic demonstration data

---

## 1. Architecture Overview

CHENQO PharmaRisk Intelligence is a modular pharmaceutical supply chain risk intelligence and decision-support platform.

The platform integrates relational data engineering, mathematical risk assessment, disruption simulation, predictive machine learning, financial analytics and interactive business intelligence.

Its architecture separates data preparation, analytical processing, presentation and validation to improve maintainability, reproducibility and transparency.

## 2. Technical Specifications

| Component | Specification |
|---|---|
| Programming language | Python |
| Analytical database | DuckDB |
| Query language | SQL |
| Data processing | Pandas and NumPy |
| Machine learning | Scikit-learn |
| Dashboard framework | Streamlit |
| Interactive visualization | Plotly |
| Software testing | Pytest |
| Architecture modelling | Mermaid |
| Source datasets | 6 |
| Business records | 16,092 |
| Dataset attributes | 67 |
| Analytical SQL views | 10 |
| Dashboard modules | 6 |
| Architecture diagrams | 8 |

## 3. Architectural Design Principles

- Modular separation of analytical responsibilities.
- Reproducible data generation and processing.
- Validated relational data relationships.
- Transparent mathematical risk assessment.
- Chronological predictive model evaluation.
- Explicit operational and financial assumptions.
- Configurable management decision preferences.
- Automated analytical and software validation.
- Human oversight of strategic recommendations.

## 4. Architecture Diagrams

### 4.1. System Architecture

The overall platform architecture integrates synthetic data generation, data engineering, analytical engines, interactive dashboards and strategic decision support.

[View Mermaid source](../assets/diagrams/01_system_architecture.mmd)

```mermaid
flowchart TD
    subgraph L1["01 — DATA SOURCE LAYER"]
        A["Synthetic Data Generator"]
        B["Six Relational CSV Datasets"]
        A --> B
    end

    subgraph L2["02 — DATA ENGINEERING LAYER"]
        C["Data Quality Validation"]
        D[("DuckDB Database")]
        E["10 Analytical SQL Views"]
        C --> D --> E
    end

    subgraph L3["03 — ANALYTICAL INTELLIGENCE LAYER"]
        F["Descriptive Analytics"]
        G["Mathematical Risk Engine"]
        H["Disruption Simulation"]
        I["Predictive Machine Learning"]
        J["Financial Analytics"]
    end

    subgraph L4["04 — BUSINESS INTELLIGENCE LAYER"]
        K["Executive Command Center"]
        L["Global Risk Intelligence"]
        M["Supplier and Product Intelligence"]
        N["Scenario Laboratory"]
        O["Predictive Intelligence"]
        P["Financial and Decision Intelligence"]
    end

    subgraph L5["05 — DECISION SUPPORT LAYER"]
        Q["Risk Prioritization"]
        R["Mitigation Evaluation"]
        S["Management Recommendations"]
    end

    B --> C
    E --> F & G & H & I & J

    F --> K
    G --> K & L & M
    H --> N & P
    I --> O
    J --> P

    K & L & M & O --> Q
    N & P --> R
    Q & R --> S

    T["Automated Testing and Validation"]
    T -.-> L2
    T -.-> L3
    T -.-> L4

    classDef source fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef engineering fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef analytics fill:#CCFBF1,stroke:#168B91,color:#102B40
    classDef dashboard fill:#F1F5F9,stroke:#64748B,color:#102B40
    classDef decision fill:#102B40,stroke:#168B91,color:#FFFFFF
    classDef validation fill:#FEF3C7,stroke:#D4A017,color:#102B40

    class A,B source
    class C,D,E engineering
    class F,G,H,I,J analytics
    class K,L,M,N,O,P dashboard
    class Q,R,S decision
    class T validation

flowchart TD
    subgraph L1["01 — DATA SOURCE LAYER"]
        A["Synthetic Data Generator"]
        B["Six Relational CSV Datasets"]
        A --> B
    end

    subgraph L2["02 — DATA ENGINEERING LAYER"]
        C["Data Quality Validation"]
        D[("DuckDB Database")]
        E["10 Analytical SQL Views"]
        C --> D --> E
    end

    subgraph L3["03 — ANALYTICAL INTELLIGENCE LAYER"]
        F["Descriptive Analytics"]
        G["Mathematical Risk Engine"]
        H["Disruption Simulation"]
        I["Predictive Machine Learning"]
        J["Financial Analytics"]
    end

    subgraph L4["04 — BUSINESS INTELLIGENCE LAYER"]
        K["Executive Command Center"]
        L["Global Risk Intelligence"]
        M["Supplier and Product Intelligence"]
        N["Scenario Laboratory"]
        O["Predictive Intelligence"]
        P["Financial and Decision Intelligence"]
    end

    subgraph L5["05 — DECISION SUPPORT LAYER"]
        Q["Risk Prioritization"]
        R["Mitigation Evaluation"]
        S["Management Recommendations"]
    end

    B --> C
    E --> F & G & H & I & J

    F --> K
    G --> K & L & M
    H --> N & P
    I --> O
    J --> P

    K & L & M & O --> Q
    N & P --> R
    Q & R --> S

    T["Automated Testing and Validation"]
    T -.-> L2
    T -.-> L3
    T -.-> L4

    classDef source fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef engineering fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef analytics fill:#CCFBF1,stroke:#168B91,color:#102B40
    classDef dashboard fill:#F1F5F9,stroke:#64748B,color:#102B40
    classDef decision fill:#102B40,stroke:#168B91,color:#FFFFFF
    classDef validation fill:#FEF3C7,stroke:#D4A017,color:#102B40

    class A,B source
    class C,D,E engineering
    class F,G,H,I,J analytics
    class K,L,M,N,O,P dashboard
    class Q,R,S decision
    class T validation
```

---

### 4.2. Entity Relationship Diagram

The relational data model consists of six business entities, 67 attributes, 16,092 records and nine validated logical relationships.

[View Mermaid source](../assets/diagrams/02_entity_relationship.mmd)

```mermaid
erDiagram

    COUNTRIES ||--o{ SUPPLIERS : hosts
    COUNTRIES ||--o{ SHIPMENTS : originates
    COUNTRIES ||--o{ SHIPMENTS : receives

    SUPPLIERS ||--o{ SUPPLY_CONTRACTS : maintains
    PRODUCTS ||--o{ SUPPLY_CONTRACTS : covered_by

    SUPPLY_CONTRACTS ||--o{ SHIPMENTS : governs
    SUPPLIERS ||--o{ SHIPMENTS : dispatches
    PRODUCTS ||--o{ SHIPMENTS : transported_in
    PRODUCTS ||--o{ INVENTORY : monitored_in

    COUNTRIES {
        string country_code PK
        string country_name
        string region
        float geopolitical_risk
        float logistics_risk
        float regulatory_risk
        float country_risk_score
    }

    SUPPLIERS {
        string supplier_id PK
        string supplier_name
        string country_code FK
        string supplier_type
        int years_in_operation
        int annual_capacity_units
        float on_time_delivery_rate
        float quality_acceptance_rate
        float financial_stability_score
        float compliance_score
        float average_lead_time_days
        boolean cold_chain_capable
    }

    PRODUCTS {
        string product_id PK
        string product_name
        string therapeutic_category
        string criticality
        boolean cold_chain_required
        int shelf_life_months
        float unit_cost_usd
        float unit_selling_price_usd
        int monthly_demand_units
        int safety_stock_days
    }

    SUPPLY_CONTRACTS {
        string contract_id PK
        string product_id FK
        string supplier_id FK
        float allocation_share
        float contract_unit_cost_usd
        date contract_start_date
        date contract_end_date
        string contract_status
    }

    SHIPMENTS {
        string shipment_id PK
        string contract_id FK
        string supplier_id FK
        string product_id FK
        string origin_country FK
        string destination_country FK
        date order_date
        date expected_delivery_date
        date actual_delivery_date
        string transport_mode
        int planned_lead_time_days
        int actual_lead_time_days
        int delay_days
        int ordered_units
        int received_units
        float shipment_value_usd
        float freight_cost_usd
        boolean disruption_flag
        string disruption_reason
    }

    INVENTORY {
        string inventory_id PK
        string product_id FK
        date month
        int opening_stock_units
        int replenishment_units
        int demand_units
        int fulfilled_units
        int shortage_units
        int closing_stock_units
        float days_of_inventory
        float inventory_value_usd
    }
```

---

### 4.3. Analytical Data Pipeline

The reproducible analytical pipeline connects source generation, database construction, risk assessment, simulation, predictive modelling and validation.

[View Mermaid source](../assets/diagrams/03_data_pipeline.mmd)

```mermaid
flowchart TD

    subgraph SOURCE["01 - DATA GENERATION"]
        A["Synthetic Data Generation - Script 02"]
        B["Six Raw CSV Datasets"]
        C{"Data Quality Validation"}
        A --> B --> C
    end

    subgraph DATABASE["02 - DATA ENGINEERING"]
        D["DuckDB Construction - Script 03"]
        E{"Database Validation"}
        F["10 Analytical SQL Views"]
        D --> E
        E -->|Pass| F
    end

    subgraph ANALYTICS["03 - ANALYTICAL PROCESSING"]
        G["Risk Assessment - Script 04"]
        H["Disruption Simulation - Script 05"]
        I["Predictive Modelling - Script 06"]
    end

    subgraph OUTPUT["04 - ANALYTICAL OUTPUTS"]
        J["Supplier and Product Risk Registers"]
        K["Scenario and Financial Results"]
        L["Model Performance and Predictions"]
        M["Processed CSV and JSON Outputs"]
    end

    subgraph APPLICATION["05 - APPLICATION LAYER"]
        N["Streamlit Intelligence Platform"]
        O["Six Interactive Dashboard Modules"]
        N --> O
    end

    subgraph VALIDATION["06 - QUALITY ASSURANCE"]
        P["Dashboard Integration Validation - Script 07"]
        Q["Independent Pytest Suite"]
        R["Validation Reports and Evidence"]
        P & Q --> R
    end

    S["Investigate and Correct Failure"]

    C -->|Pass| D
    C -->|Fail| S
    E -->|Fail| S

    F --> G & H & I

    G --> J
    H --> K
    I --> L

    J & K & L --> M

    F --> N
    M --> N

    O --> P
    F & M --> Q

    classDef source fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef engineering fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef analytics fill:#CCFBF1,stroke:#168B91,color:#102B40
    classDef output fill:#F1F5F9,stroke:#64748B,color:#102B40
    classDef application fill:#102B40,stroke:#168B91,color:#FFFFFF
    classDef validation fill:#FEF3C7,stroke:#D4A017,color:#102B40
    classDef failure fill:#FEE2E2,stroke:#DC2626,color:#991B1B

    class A,B source
    class D,F engineering
    class G,H,I analytics
    class J,K,L,M output
    class N,O application
    class C,E,P,Q,R validation
    class S failure
```

---

### 4.4. Mathematical Risk Engine

The Pharmaceutical Supply Chain Vulnerability Index (PSCVI) combines normalized supplier and product risk dimensions using weighted mathematical models.

[View Mermaid source](../assets/diagrams/04_risk_engine.mmd)

```mermaid
flowchart TD

    subgraph INPUT["01 - RISK INPUTS"]
        A["Supplier Performance Data"]
        B["Country Risk Indicators"]
        C["Product and Contract Data"]
        D["Inventory and Demand Data"]
    end

    subgraph SUPPLIER["02 - SUPPLIER RISK MODEL"]
        E["Delivery Risk - 25%"]
        F["Geographic Risk - 20%"]
        G["Compliance Risk - 20%"]
        H["Financial Risk - 15%"]
        I["Quality Risk - 10%"]
        J["Lead Time Risk - 10%"]

        K["Normalize Risk Dimensions to 0-100"]
        L["Weighted Supplier Risk Score"]

        E & F & G & H & I & J --> K
        K --> L
    end

    subgraph PRODUCT["03 - PRODUCT VULNERABILITY MODEL"]
        M["Supplier Risk - 30%"]
        N["Supplier Concentration Risk - 20%"]
        O["Inventory Risk - 25%"]
        P["Product Criticality Risk - 15%"]
        Q["Cold Chain Risk - 10%"]

        R["Normalize Risk Dimensions to 0-100"]
        S["Weighted Product Risk Score"]

        M & N & O & P & Q --> R
        R --> S
    end

    subgraph ENTERPRISE["04 - ENTERPRISE RISK AGGREGATION"]
        T["Monthly Demand Value Weights"]
        U["Enterprise PSCVI Score"]
        T --> U
    end

    subgraph CLASSIFICATION["05 - RISK CLASSIFICATION"]
        V["Low: 0 to below 25"]
        W["Moderate: 25 to below 50"]
        X["High: 50 to below 75"]
        Y["Critical: 75 to 100"]
    end

    subgraph DECISION["06 - DECISION SUPPORT"]
        Z["Supplier Risk Register"]
        AA["Product Risk Register"]
        AB["Primary Risk Drivers"]
        AC["Risk Prioritization"]
        AD["Recommended Mitigation Actions"]
    end

    A --> E & G & H & I & J
    B --> F

    L --> M
    C --> M & N & P & Q
    D --> O & T

    S --> U

    L & S & U --> CLASSIFICATION

    L --> Z
    S --> AA
    Z & AA --> AB
    CLASSIFICATION --> AC
    AB & AC --> AD

    classDef input fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef dimension fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef process fill:#CCFBF1,stroke:#168B91,color:#102B40
    classDef score fill:#102B40,stroke:#168B91,color:#FFFFFF
    classDef low fill:#DCFCE7,stroke:#16A34A,color:#166534
    classDef moderate fill:#FEF3C7,stroke:#D4A017,color:#92400E
    classDef high fill:#FFEDD5,stroke:#EA580C,color:#9A3412
    classDef critical fill:#FEE2E2,stroke:#DC2626,color:#991B1B
    classDef output fill:#F1F5F9,stroke:#64748B,color:#102B40

    class A,B,C,D input
    class E,F,G,H,I,J,M,N,O,P,Q dimension
    class K,R,T process
    class L,S,U score
    class V low
    class W moderate
    class X high
    class Y critical
    class Z,AA,AB,AC,AD output
```

---

### 4.5. Disruption Simulation and Financial Impact

The simulation engine evaluates six disruption scenarios and four mitigation strategies, measuring operational shortages, fulfilment and economic impact.

[View Mermaid source](../assets/diagrams/05_disruption_simulation.mmd)

```mermaid
flowchart TD

    subgraph INPUT["01 - SCENARIO CONFIGURATION"]
        A["Affected Country or Global Network"]
        B["Disruption Severity"]
        C["Disruption Duration"]
        D["Demand Surge"]
    end

    subgraph DATA["02 - BASELINE DATA"]
        E["Product Demand and Criticality"]
        F["Supplier Contract Allocations"]
        G["Available Inventory"]
        H["Product Costs and Selling Prices"]
    end

    subgraph SIMULATION["03 - DISRUPTION SIMULATION"]
        I["Calculate Scenario Demand"]
        J["Calculate Affected Supply Share"]
        K["Estimate Supply Loss"]
        L["Calculate Remaining Supply"]
        M["Calculate Pre-Mitigation Shortage"]

        J --> K --> L --> M
        I --> M
    end

    subgraph MITIGATION["04 - MITIGATION STRATEGIES"]
        N["No Mitigation"]
        O["Alternative Sourcing"]
        P["Emergency Procurement"]
        Q["Combined Response"]
    end

    subgraph OPERATIONAL["05 - OPERATIONAL IMPACT"]
        R["Recovered Supply Units"]
        S["Final Shortage Units"]
        T["Demand Fulfilment Rate"]
        U["Critical Products with Shortages"]

        R --> S
        S --> T & U
    end

    subgraph FINANCIAL["06 - FINANCIAL IMPACT"]
        V["Revenue Exposure"]
        W["Lost Contribution Margin"]
        X["Mitigation Premium Costs"]
        Y["Total Economic Impact"]
        Z["Net Mitigation Benefit"]

        W & X --> Y
        Y --> Z
    end

    subgraph DECISION["07 - STRATEGIC DECISION SUPPORT"]
        AA["Compare Four Response Strategies"]
        AB["Lowest Economic Impact Strategy"]
        AC["Continuity Priority Strategy"]
        AD["Management Recommendations"]

        AA --> AB & AC
        AB & AC --> AD
    end

    A & F --> J
    B & C --> K
    C & D & E --> I
    G --> M

    M --> N & O & P & Q
    N & O & P & Q --> R
    M --> S

    S & H --> V & W
    R & H --> X
    M --> Z

    T & U & Y & Z --> AA

    classDef input fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef data fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef process fill:#CCFBF1,stroke:#168B91,color:#102B40
    classDef strategy fill:#F1F5F9,stroke:#64748B,color:#102B40
    classDef impact fill:#FEF3C7,stroke:#D4A017,color:#102B40
    classDef decision fill:#102B40,stroke:#168B91,color:#FFFFFF

    class A,B,C,D input
    class E,F,G,H data
    class I,J,K,L,M process
    class N,O,P,Q strategy
    class R,S,T,U,V,W,X,Y,Z impact
    class AA,AB,AC,AD decision
```

---

### 4.6. Predictive Machine Learning Architecture

The predictive workflow incorporates chronological partitioning, outcome-availability filtering, preprocessing, model selection, held-out evaluation and permutation feature importance.

[View Mermaid source](../assets/diagrams/06_machine_learning.mmd)

```mermaid
flowchart TD

    subgraph SOURCE["01 - MACHINE LEARNING DATA SOURCE"]
        A["15,000 Historical Synthetic Shipments"]
        B["DuckDB Prediction Dataset"]
        C["16 Pre-Shipment Predictor Variables"]
        D["Binary Disruption Target"]

        A --> B
        B --> C & D
    end

    subgraph PARTITION["02 - CHRONOLOGICAL DATA PARTITIONING"]
        E["Sort Records by Order Date"]
        F["Training Set - 9,618 Records"]
        G["Validation Set - 1,595 Records"]
        H["Held-Out Test Set - 2,347 Records"]
        I["Exclude 1,440 Records with Unavailable Outcomes"]

        E --> F & G & H & I
    end

    subgraph PREPROCESS["03 - PREPROCESSING PIPELINE"]
        J["Numerical Feature Imputation"]
        K["Numerical Feature Scaling"]
        L["Categorical Feature Imputation"]
        M["One-Hot Encoding"]
        N["Scikit-Learn Preprocessing Pipeline"]

        J --> K --> N
        L --> M --> N
    end

    subgraph TRAINING["04 - MODEL DEVELOPMENT"]
        O["Logistic Regression"]
        P["Random Forest Classifier"]
        Q["Validation Probability Predictions"]

        O & P --> Q
    end

    subgraph SELECTION["05 - MODEL SELECTION"]
        R["Validation F1 Threshold Optimization"]
        S["Compare Validation Average Precision"]
        T["ROC-AUC as Secondary Criterion"]
        U["Select Champion Model"]
        V["Logistic Regression Champion"]

        R & S & T --> U
        U --> V
    end

    subgraph EVALUATION["06 - INDEPENDENT TEST EVALUATION"]
        W["Accuracy and Balanced Accuracy"]
        X["Precision, Recall and F1"]
        Y["ROC-AUC and Average Precision"]
        Z["Brier Score and Calibration"]
        AA["Confusion Matrix"]
    end

    subgraph EXPLAINABILITY["07 - EXPLAINABLE PREDICTIVE INTELLIGENCE"]
        AB["Permutation Feature Importance"]
        AC["Disruption Probability"]
        AD["Predicted Risk Classification"]
        AE["Review Capacity Analysis"]
        AF["Shipment Prioritization"]

        AC --> AD
        AC --> AE --> AF
    end

    subgraph OUTPUT["08 - MODEL OUTPUT AND DECISION SUPPORT"]
        AG["Serialized Champion Model"]
        AH["Model Performance Reports"]
        AI["Shipment Prediction Register"]
        AJ["Predictive Intelligence Dashboard"]
        AK["Recommended Review Actions"]

        AG & AH & AI --> AJ
        AJ --> AK
    end

    C & D --> E

    F --> J & L
    N --> O & P

    G --> Q
    Q --> R & S & T

    H & V --> W & X & Y & Z & AA

    H & V --> AB & AC

    V --> AG
    W & X & Y & Z & AA & AB --> AH
    AC & AD & AF --> AI

    classDef source fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef partition fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef process fill:#CCFBF1,stroke:#168B91,color:#102B40
    classDef model fill:#F1F5F9,stroke:#64748B,color:#102B40
    classDef evaluation fill:#FEF3C7,stroke:#D4A017,color:#102B40
    classDef champion fill:#102B40,stroke:#168B91,color:#FFFFFF
    classDef excluded fill:#FEE2E2,stroke:#DC2626,color:#991B1B

    class A,B,C,D source
    class E,F,G,H partition
    class I excluded
    class J,K,L,M,N process
    class O,P,Q model
    class R,S,T,W,X,Y,Z,AA evaluation
    class U,V champion
    class AB,AC,AD,AE,AF process
    class AG,AH,AI model
    class AJ,AK champion
```

---

### 4.7. Financial and Strategic Decision Intelligence

The decision framework combines normalized economic and supply continuity criteria with configurable management preferences to rank response strategies.

[View Mermaid source](../assets/diagrams/07_decision_intelligence.mmd)

```mermaid
flowchart TD

    subgraph INPUT["01 - ANALYTICAL INPUTS"]
        A["Supplier and Product Risk Assessment"]
        B["Disruption Simulation Results"]
        C["Financial Exposure Analysis"]
        D["Management Continuity Preference"]
    end

    subgraph STRATEGIES["02 - RESPONSE STRATEGIES"]
        E["No Mitigation"]
        F["Alternative Sourcing"]
        G["Emergency Procurement"]
        H["Combined Response"]
    end

    subgraph CRITERIA["03 - DECISION CRITERIA"]
        I["Total Economic Impact"]
        J["Final Shortage Units"]
        K["Critical Products with Shortages"]
    end

    subgraph NORMALIZATION["04 - SCORE NORMALIZATION"]
        L["Min-Max Normalization"]
        M["Lower Values Represent Better Outcomes"]
        N["Convert Criteria to 0-100 Scores"]

        L --> M --> N
    end

    subgraph SCORING["05 - MULTI-CRITERIA SCORING"]
        O["Economic Performance Score"]
        P["Shortage Reduction Score"]
        Q["Critical Product Continuity Score"]
        R["Combined Continuity Score"]

        P & Q --> R
    end

    subgraph WEIGHTING["06 - MANAGEMENT PREFERENCE"]
        S["Economic Priority Weight"]
        T["Continuity Priority Weight"]
        U["Weighted Decision Score"]

        S & T --> U
    end

    subgraph RANKING["07 - STRATEGY RANKING"]
        V["Rank Strategies by Decision Score"]
        W["Apply Deterministic Tie-Breaking"]
        X["Highest-Ranked Response Strategy"]

        V --> W --> X
    end

    subgraph OUTPUT["08 - EXECUTIVE DECISION SUPPORT"]
        Y["Financial Intelligence Dashboard"]
        Z["Interactive Decision Strategy Matrix"]
        AA["Economic and Continuity Trade-Offs"]
        AB["Management Review and Final Decision"]

        Y & Z --> AA --> AB
    end

    B --> E & F & G & H
    E & F & G & H --> I & J & K

    I & J & K --> L
    N --> O & P & Q

    D --> S & T
    O & R --> U

    U --> V
    X --> Z
    C --> Y
    A --> AA
    I & J & K --> Y

    classDef input fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef strategy fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef criteria fill:#FEF3C7,stroke:#D4A017,color:#102B40
    classDef process fill:#CCFBF1,stroke:#168B91,color:#102B40
    classDef score fill:#F1F5F9,stroke:#64748B,color:#102B40
    classDef decision fill:#102B40,stroke:#168B91,color:#FFFFFF

    class A,B,C,D input
    class E,F,G,H strategy
    class I,J,K criteria
    class L,M,N process
    class O,P,Q,R,S,T score
    class U,V,W,X decision
    class Y,Z,AA process
    class AB decision
```

---

### 4.8. Quality Assurance and Independent Validation

The validation framework combines pipeline controls, independent software tests, integration testing and release-readiness assessment.

[View Mermaid source](../assets/diagrams/08_validation_framework.mmd)

```mermaid
flowchart TD

    subgraph SOURCE["01 - VALIDATION SCOPE"]
        A["Synthetic Source Datasets"]
        B["DuckDB Database and SQL Views"]
        C["Analytical Engines"]
        D["Predictive Machine Learning Models"]
        E["Streamlit Dashboard Application"]
    end

    subgraph PIPELINE["02 - PIPELINE VALIDATION"]
        F["Data Generation - 30 Controls"]
        G["Database Construction - 37 Controls"]
        H["Risk Assessment - 20 Controls"]
        I["Disruption Simulation - 208 Controls"]
        J["Predictive Analytics - 33 Controls"]

        K["328 Pipeline Controls Passed"]

        F & G & H & I & J --> K
    end

    subgraph INDEPENDENT["03 - INDEPENDENT PYTEST VALIDATION"]
        L["Data Integrity - 37 Tests"]
        M["Risk Engine - 24 Tests"]
        N["Simulation Engine - 19 Tests"]
        O["Predictive Engine - 18 Tests"]
        P["Financial Decisions - 17 Tests"]

        Q["115 Independent Tests Passed"]

        L & M & N & O & P --> Q
    end

    subgraph INTEGRATION["04 - DASHBOARD INTEGRATION VALIDATION"]
        R["Required File Verification"]
        S["Python Syntax and Import Checks"]
        T["Database and Analytical Reconciliation"]
        U["Dashboard Rendering Tests"]
        V["Interactive Component Testing"]
        W["Source File Integrity Verification"]

        X["Integration Acceptance Pending"]

        R & S & T & U & V & W --> X
    end

    subgraph EVIDENCE["05 - VALIDATION EVIDENCE"]
        Y["Pipeline Validation CSV Reports"]
        Z["Independent Pytest Results"]
        AA["Dashboard Integration Reports"]
        AB["Validation Summary Documentation"]
    end

    subgraph RELEASE["06 - RELEASE READINESS"]
        AC["443 Recorded Successful Checks"]
        AD["Review Warnings and Outstanding Controls"]
        AE{"Release Acceptance Criteria Met"}
        AF["GitHub Publication Readiness"]
        AG["Investigate and Correct Outstanding Issues"]
    end

    A --> F & L
    B --> G & L
    C --> H & I & M & N & P
    D --> J & O
    E --> R & S & T & U & V & W

    K --> Y
    Q --> Z
    X --> AA

    Y & Z & AA --> AB

    K & Q --> AC
    AC & X & AB --> AD
    AD --> AE

    AE -->|Yes| AF
    AE -->|No| AG

    classDef source fill:#E0F2FE,stroke:#0369A1,color:#102B40
    classDef validation fill:#DBEAFE,stroke:#2563EB,color:#102B40
    classDef passed fill:#DCFCE7,stroke:#16A34A,color:#166534
    classDef pending fill:#FEF3C7,stroke:#D4A017,color:#92400E
    classDef evidence fill:#F1F5F9,stroke:#64748B,color:#102B40
    classDef decision fill:#102B40,stroke:#168B91,color:#FFFFFF
    classDef failure fill:#FEE2E2,stroke:#DC2626,color:#991B1B

    class A,B,C,D,E source
    class F,G,H,I,J,L,M,N,O,P validation
    class K,Q,AC passed
    class R,S,T,U,V,W validation
    class X,AD pending
    class Y,Z,AA,AB evidence
    class AE,AF decision
    class AG failure
```

---

## 5. Architectural Limitations

- All business data are synthetic.
- Logical foreign-key relationships are validated but are not database-enforced constraints.
- Inventory records are generated independently of shipment receipts.
- Risk weights are illustrative and have not been empirically calibrated.
- Simulation results depend on assumed recovery factors, supply availability and mitigation costs.
- Predictive models have modest discrimination and are not validated for operational forecasting.
- Decision rankings depend on selected criteria and management preferences.
- Final dashboard integration acceptance and Mermaid visual rendering require verification.

## 6. Related Documentation

- [Project README](../README.md)
- [Analytical Methodology](METHODOLOGY.md)
- [Data Dictionary](DATA_DICTIONARY.md)
- [Machine Learning Model Card](MODEL_CARD.md)
- [Validation Report](VALIDATION_REPORT.md)
- [User Guide](USER_GUIDE.md)
- [Project Limitations](LIMITATIONS.md)

---

**CHENQO PharmaRisk Intelligence**

*Turning Data into Tomorrow*
