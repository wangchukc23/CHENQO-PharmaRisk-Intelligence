
# Data Dictionary

## CHENQO PharmaRisk Intelligence

**Pharmaceutical Supply Chain Risk Intelligence and Decision Support Platform**

**Author:** Cheki Wangchuk  
**Version:** 1.0.0  
**Data Classification:** Synthetic Demonstration Data  
**Database Engine:** DuckDB  
**Source Format:** CSV  

---

## 1. Purpose

This data dictionary provides standardized definitions of the
source entities, attributes, logical data types, business meanings,
measurement units, relationships and data quality requirements
used within CHENQO PharmaRisk Intelligence.

It supports:

- Data governance and metadata management.
- Consistent interpretation of analytical variables.
- Relational database development.
- Mathematical risk assessment.
- Predictive machine learning.
- Operational and financial simulation.
- Analytical reproducibility.
- Technical maintenance and future development.

All data are synthetic and intended for analytical demonstration.

---

## 2. Dataset Inventory

| Entity | Source File | Records | Attributes |
|---|---|---:|---:|
| Countries | countries.csv | 12 | 7 |
| Suppliers | suppliers.csv | 120 | 12 |
| Products | products.csv | 60 | 10 |
| Supply Contracts | supply_contracts.csv | 180 | 8 |
| Shipments | shipments.csv | 15,000 | 19 |
| Inventory | inventory.csv | 720 | 11 |
| **Total** | **6 files** | **16,092** | **67** |

Source directory:

`data/raw/`

Analytical database:

`database/pharmarisk.duckdb`

---

## 3. Data Standards

### 3.1 Logical Data Types

| Data Type | Description |
|---|---|
| String | Textual identifiers, names and categories |
| Integer | Whole-number measurements and counts |
| Decimal | Continuous numerical measurements |
| Boolean | Binary true or false indicators |
| Date | Calendar date |
| Binary | Numerical indicator represented by 0 or 1 |

These are logical documentation types. Physical database types
can be inspected directly from the DuckDB schema.

### 3.2 Measurement Standards

| Measurement | Standard |
|---|---|
| Currency | United States Dollar (USD) |
| Quantity | Pharmaceutical product units |
| Lead time | Calendar days |
| Inventory coverage | Days |
| Shelf life | Months |
| Allocation shares | Proportion from 0 to 1 |
| Supplier performance rates | Proportion from 0 to 1 |
| Risk scores | Scale from 0 to 100 |
| Dashboard percentage indicators | Scale from 0 to 100 |
| Country identifiers | ISO 3166-1 alpha-3 codes |

### 3.3 Identifier Conventions

| Entity | Identifier | Example |
|---|---|---|
| Countries | country_code | USA |
| Suppliers | supplier_id | SUP-0001 |
| Products | product_id | PRD-0001 |
| Supply Contracts | contract_id | Unique contract identifier |
| Shipments | shipment_id | Unique shipment identifier |
| Inventory | inventory_id | Unique inventory identifier |

---

## 4. Entity-Level Data Dictionary

## 4.1 Countries

**Source:** `data/raw/countries.csv`

**Database table:** `countries`

**Records:** 12

**Attributes:** 7

**Primary key:** `country_code`

### Business Purpose

Provides geographic classifications and synthetic country-level
risk indicators for supplier vulnerability assessment, procurement
exposure analysis and disruption simulation.

### Attribute Definitions

| Attribute | Logical Type | Unit / Domain | Business Definition |
|---|---|---|---|
| country_code | String | ISO alpha-3 | Unique country identifier |
| country_name | String | Text | Country name |
| region | String | Category | Geographic region classification |
| geopolitical_risk | Decimal | 0–100 | Synthetic geopolitical vulnerability score |
| logistics_risk | Decimal | 0–100 | Synthetic transportation and logistics vulnerability score |
| regulatory_risk | Decimal | 0–100 | Synthetic regulatory vulnerability score |
| country_risk_score | Decimal | 0–100 | Weighted composite country risk score |

### Geographic Coverage

| Country Code | Country |
|---|---|
| USA | United States |
| CAN | Canada |
| MEX | Mexico |
| IND | India |
| CHN | China |
| DEU | Germany |
| CHE | Switzerland |
| IRL | Ireland |
| JPN | Japan |
| SGP | Singapore |
| KOR | South Korea |
| BRA | Brazil |

### Derived Attribute

The composite country risk score is calculated as:

$$
CR = 0.40G + 0.35L + 0.25R
$$

Where G, L and R represent geopolitical, logistics and
regulatory risk respectively.

### Data Quality Requirements

- Country identifiers must be unique.
- Country identifiers must not be missing.
- Risk scores must remain between 0 and 100.
- Geographic classifications must be consistent.

### Analytical Applications

- Geographic procurement exposure.
- Country vulnerability assessment.
- Regional risk comparison.
- Supplier geographic risk.
- Country-specific disruption simulation.

---

## 4.2 Suppliers

**Source:** `data/raw/suppliers.csv`

**Database table:** `suppliers`

**Records:** 120

**Attributes:** 12

**Primary key:** `supplier_id`

**Logical foreign key:** `country_code`

### Business Purpose

Represents pharmaceutical suppliers and their synthetic operational,
financial, quality, regulatory and logistical characteristics.

### Attribute Definitions

| Attribute | Logical Type | Unit / Domain | Business Definition |
|---|---|---|---|
| supplier_id | String | Unique identifier | Primary supplier identifier |
| supplier_name | String | Text | Synthetic supplier name |
| country_code | String | ISO alpha-3 | Country in which the supplier is located |
| supplier_type | String | Category | Supplier business classification |
| years_in_operation | Integer | Years | Supplier operating history |
| annual_capacity_units | Integer | Units/year | Illustrative annual production capacity |
| on_time_delivery_rate | Decimal | 0–1 | Synthetic supplier delivery reliability rate |
| quality_acceptance_rate | Decimal | 0–1 | Synthetic proportion of accepted product quality |
| financial_stability_score | Decimal | 0–100 | Synthetic financial stability indicator |
| compliance_score | Decimal | 0–100 | Synthetic regulatory compliance indicator |
| average_lead_time_days | Integer | Days | Illustrative average supplier lead time |
| cold_chain_capable | Boolean | True/False | Indicates whether the supplier has cold chain capability |

### Interpretation Notes

Higher financial stability and compliance scores indicate
more favourable supplier characteristics.

Higher delivery and quality acceptance rates indicate
stronger synthetic operational performance.

The annual capacity attribute is descriptive and is not
enforced as a network-wide simulation capacity constraint.

The supplier on-time delivery rate is a synthetic supplier
characteristic and should not be confused with observed
on-time performance calculated from shipment records.

### Data Quality Requirements

- Supplier identifiers must be unique.
- Country codes must match the countries entity.
- Performance rates must remain between 0 and 1.
- Financial and compliance scores must remain between 0 and 100.
- Capacity and lead time measurements must be positive.
- Cold chain capability must be represented consistently.

### Analytical Applications

- Supplier vulnerability assessment.
- Supplier performance monitoring.
- Supplier prioritization.
- Regulatory and financial risk assessment.
- Shipment disruption prediction.
- Geographic procurement analysis.

---

## 4.3 Products

**Source:** `data/raw/products.csv`

**Database table:** `products`

**Records:** 60

**Attributes:** 10

**Primary key:** `product_id`

### Business Purpose

Represents synthetic pharmaceutical products, therapeutic
classifications, criticality, demand, storage requirements
and financial characteristics.

### Attribute Definitions

| Attribute | Logical Type | Unit / Domain | Business Definition |
|---|---|---|---|
| product_id | String | Unique identifier | Primary product identifier |
| product_name | String | Text | Synthetic pharmaceutical product name |
| therapeutic_category | String | Category | Product therapeutic classification |
| criticality | String | Standard/Essential/Critical | Relative product supply continuity importance |
| cold_chain_required | Boolean | True/False | Indicates whether temperature-controlled handling is required |
| shelf_life_months | Integer | Months | Illustrative product shelf life |
| unit_cost_usd | Decimal | USD/unit | Baseline product acquisition cost |
| unit_selling_price_usd | Decimal | USD/unit | Illustrative product selling price |
| monthly_demand_units | Integer | Units/month | Baseline monthly product demand |
| safety_stock_days | Integer | Days | Target inventory coverage requirement |

### Criticality Classification

| Category | Assigned Risk Score |
|---|---:|
| Standard | 25 |
| Essential | 60 |
| Critical | 100 |

The assigned scores are illustrative analytical assumptions.

They do not represent clinically validated pharmaceutical
criticality classifications.

### Financial Interpretation

Unit contribution margin is calculated as:

$$
CM = P-C
$$

Where:

- P is the unit selling price.
- C is the baseline unit cost.

### Data Quality Requirements

- Product identifiers must be unique.
- Criticality must use an approved category.
- Unit costs and selling prices must be positive.
- Monthly demand must be positive.
- Shelf life and safety stock requirements must be valid.
- Cold chain requirements must be represented consistently.

### Analytical Applications

- Product vulnerability assessment.
- Demand and inventory analysis.
- Critical product prioritization.
- Supplier concentration analysis.
- Disruption impact simulation.
- Financial exposure estimation.

---

## 4.4 Supply Contracts

**Source:** `data/raw/supply_contracts.csv`

**Database table:** `supply_contracts`

**Records:** 180

**Attributes:** 8

**Primary key:** `contract_id`

**Logical foreign keys:**

- `product_id`
- `supplier_id`

### Business Purpose

Represents the contractual allocation of pharmaceutical
products across suppliers.

The entity connects supplier characteristics with
product-level procurement dependencies.

### Attribute Definitions

| Attribute | Logical Type | Unit / Domain | Business Definition |
|---|---|---|---|
| contract_id | String | Unique identifier | Primary contract identifier |
| product_id | String | Product identifier | Product covered by the contract |
| supplier_id | String | Supplier identifier | Supplier assigned to the contract |
| allocation_share | Decimal | 0–1 | Proportion of product supply allocated to the supplier |
| contract_unit_cost_usd | Decimal | USD/unit | Illustrative contracted acquisition cost |
| contract_start_date | Date | Calendar date | Contract commencement date |
| contract_end_date | Date | Calendar date | Contract expiration date |
| contract_status | String | Category | Recorded contract status |

### Allocation Structure

Each product is associated with three distinct suppliers.

The allocation shares for each product sum to one:

$$
\sum_{i=1}^{3}s_{pi}=1
$$

### Concentration Measurement

The Herfindahl-Hirschman Index is calculated using
contract allocation shares:

$$
HHI_p=\sum_{i=1}^{3}s_{pi}^{2}
$$

The effective number of suppliers is:

$$
N_{effective}=\frac{1}{HHI_p}
$$

### Data Quality Requirements

- Contract identifiers must be unique.
- Product identifiers must match the products entity.
- Supplier identifiers must match the suppliers entity.
- Allocation shares must remain within the permitted range.
- Product allocation shares must sum to one within tolerance.
- Each product must have three distinct contracted suppliers.
- Contract end dates must not precede start dates.
- Contract unit costs must be positive.

### Analytical Applications

- Supplier concentration assessment.
- Procurement dependency analysis.
- Allocation-weighted supplier vulnerability.
- Country-specific supply exposure.
- Disruption simulation.
- Alternative sourcing assessment.

---

## 4.5 Shipments

**Source:** `data/raw/shipments.csv`

**Database table:** `shipments`

**Records:** 15,000

**Attributes:** 19

**Primary key:** `shipment_id`

**Logical foreign keys:**

- `contract_id`
- `supplier_id`
- `product_id`
- `origin_country`
- `destination_country`

### Business Purpose

Represents synthetic pharmaceutical shipment transactions,
including planned and actual delivery performance,
shipment quantities, transportation expenditure and
disruption outcomes.

### Attribute Definitions

| Attribute | Logical Type | Unit / Domain | Business Definition |
|---|---|---|---|
| shipment_id | String | Unique identifier | Primary shipment identifier |
| contract_id | String | Contract identifier | Contract associated with the shipment |
| supplier_id | String | Supplier identifier | Supplier responsible for the shipment |
| product_id | String | Product identifier | Pharmaceutical product being transported |
| origin_country | String | ISO alpha-3 | Shipment country of origin |
| destination_country | String | ISO alpha-3 | Shipment destination country |
| order_date | Date | Calendar date | Date the shipment order was placed |
| expected_delivery_date | Date | Calendar date | Planned shipment delivery date |
| actual_delivery_date | Date | Calendar date | Recorded synthetic delivery date |
| transport_mode | String | Category | Assigned shipment transportation method |
| planned_lead_time_days | Integer | Days | Planned time between order and delivery |
| actual_lead_time_days | Integer | Days | Recorded time between order and actual delivery |
| delay_days | Integer | Days | Recorded delivery delay measurement |
| ordered_units | Integer | Units | Quantity ordered |
| received_units | Integer | Units | Quantity received |
| shipment_value_usd | Decimal | USD | Recorded synthetic shipment monetary value |
| freight_cost_usd | Decimal | USD | Recorded transportation expenditure |
| disruption_flag | Binary | 0/1 | Indicates whether a synthetic disruption occurred |
| disruption_reason | String | Category | Recorded reason for shipment disruption |

### Temporal Coverage

Shipment orders cover the 2024–2025 period.

Actual delivery dates may extend into 2026.

The synthetic destination country is the United States.

### Disruption Classification

| Value | Interpretation |
|---|---|
| 0 | No recorded synthetic disruption |
| 1 | Recorded synthetic disruption |

A disruption is not necessarily equivalent to a late shipment.

The disruption indicator and delivery performance metrics
represent related but distinct analytical concepts.

### Shipment Fill Rate

$$
SFR=100\frac{\sum ReceivedUnits}{\sum OrderedUnits}
$$

### Disruption Rate

$$
DR=100\frac{\sum DisruptionFlag}{N}
$$

Where N represents the number of shipments.

### Unreceived Quantity

$$
UQ=OrderedUnits-ReceivedUnits
$$

### Data Quality Requirements

- Shipment identifiers must be unique.
- Contract, supplier and product references must be valid.
- Origin and destination country references must be valid.
- Shipment supplier and product must agree with the associated contract.
- Delivery dates must be consistent with order dates.
- Received quantities must not exceed ordered quantities.
- Ordered quantities must be positive.
- Shipment and freight values must be nonnegative.
- Disruption indicators must contain only 0 or 1.

### Predictive Modelling Restrictions

The following post-shipment attributes must not be used
as pre-shipment model predictors:

- actual_delivery_date
- actual_lead_time_days
- delay_days
- received_units
- disruption_reason

The disruption flag is used as the prediction target,
not as an explanatory variable.

Actual delivery dates are used to determine outcome
availability during chronological model partitioning.

### Analytical Applications

- Shipment performance monitoring.
- Disruption frequency analysis.
- Delivery reliability assessment.
- Procurement and freight analysis.
- Geographic exposure assessment.
- Predictive machine learning.
- Shipment review prioritization.

---

## 4.6 Inventory

**Source:** `data/raw/inventory.csv`

**Database table:** `inventory`

**Records:** 720

**Attributes:** 11

**Primary key:** `inventory_id`

**Logical foreign key:** `product_id`

### Business Purpose

Represents monthly synthetic inventory balances,
replenishment, demand fulfilment, shortages and
inventory valuation.

### Attribute Definitions

| Attribute | Logical Type | Unit / Domain | Business Definition |
|---|---|---|---|
| inventory_id | String | Unique identifier | Primary inventory record identifier |
| product_id | String | Product identifier | Product associated with the inventory record |
| month | Date | Monthly period | Inventory reporting month |
| opening_stock_units | Integer | Units | Inventory available at the beginning of the month |
| replenishment_units | Integer | Units | Inventory replenished during the month |
| demand_units | Integer | Units | Recorded synthetic monthly demand |
| fulfilled_units | Integer | Units | Quantity of demand fulfilled |
| shortage_units | Integer | Units | Quantity of demand not fulfilled |
| closing_stock_units | Integer | Units | Inventory remaining at the end of the month |
| days_of_inventory | Decimal | Days | Estimated inventory coverage |
| inventory_value_usd | Decimal | USD | Monetary value of remaining inventory |

### Temporal Coverage

The inventory dataset covers 12 months of 2025
for each of the 60 pharmaceutical products.

### Inventory Balance

$$
ClosingStock=OpeningStock+Replenishment-Fulfilled
$$

### Demand Reconciliation

$$
Demand=Fulfilled+Shortage
$$

### Demand Fill Rate

$$
DFR=100\frac{\sum FulfilledUnits}{\sum DemandUnits}
$$

### Inventory Status

The analytical layer assigns inventory status using
closing stock and inventory coverage relative to
product safety stock requirements.

| Status | Interpretation |
|---|---|
| Stockout | No closing inventory available |
| Below Safety Stock | Positive inventory but insufficient coverage |
| Adequate | Inventory coverage meets the safety stock requirement |

### Data Quality Requirements

- Inventory identifiers must be unique.
- Product identifiers must match the products entity.
- Product and month combinations must be unique.
- Inventory quantities must be nonnegative.
- Fulfilled demand must not exceed recorded demand.
- Inventory balance must reconcile.
- Shortage quantities must reconcile with unfulfilled demand.
- Inventory valuation must be nonnegative.

### Important Limitation

Inventory replenishment is generated independently
of historical shipment receipts.

Consequently, the inventory and shipment datasets
should not be interpreted as a fully integrated
physical stock movement ledger.

### Analytical Applications

- Inventory availability monitoring.
- Stockout identification.
- Safety stock assessment.
- Product vulnerability scoring.
- Demand fulfilment analysis.
- Disruption scenario initialization.

---

## 5. Relational Data Model

### 5.1 Logical Relationships

| Parent Entity | Parent Key | Child Entity | Child Key | Relationship |
|---|---|---|---|---|
| countries | country_code | suppliers | country_code | One-to-many |
| countries | country_code | shipments | origin_country | One-to-many |
| countries | country_code | shipments | destination_country | One-to-many |
| suppliers | supplier_id | supply_contracts | supplier_id | One-to-many |
| products | product_id | supply_contracts | product_id | One-to-many |
| supply_contracts | contract_id | shipments | contract_id | One-to-many |
| suppliers | supplier_id | shipments | supplier_id | One-to-many |
| products | product_id | shipments | product_id | One-to-many |
| products | product_id | inventory | product_id | One-to-many |

All nine relationships are logically validated.

The relationships are not enforced as physical foreign key
constraints within the analytical database.

### 5.2 Entity Relationship Diagram

The complete relational diagram is available in:

[Technical Architecture Documentation](ARCHITECTURE.md)

[Mermaid ERD Source](../assets/diagrams/02_entity_relationship.mmd)

---

## 6. Analytical SQL Views

| View | Primary Analytical Output |
|---|---|
| vw_executive_kpis | Enterprise supply chain indicators |
| vw_monthly_shipments | Monthly shipment performance |
| vw_supplier_performance | Supplier-level performance metrics |
| vw_country_exposure | Geographic procurement exposure |
| vw_product_concentration | Product-level supplier concentration |
| vw_latest_inventory | Latest inventory and stock status |
| vw_monthly_shortages | Monthly demand and shortage indicators |
| vw_disruption_reasons | Disruption reason aggregation |
| vw_prediction_dataset | Machine learning development dataset |
| vw_financial_exposure | Product-level financial exposure |

The analytical views provide standardized data access
for the mathematical engines and dashboard application.

---

## 7. Derived Analytical Variables

### 7.1 Risk Assessment Variables

| Variable | Unit / Domain | Definition |
|---|---|---|
| supplier_risk_score | 0–100 | Weighted supplier vulnerability score |
| supplier_risk_level | Category | Supplier vulnerability classification |
| product_risk_score | 0–100 | Weighted product vulnerability score |
| product_risk_level | Category | Product vulnerability classification |
| primary_risk_driver | Category | Largest weighted risk contribution |
| supplier_hhi | Proportion | Sum of squared supplier allocation shares |
| effective_supplier_count | Numerical | Inverse of supplier HHI |
| largest_supplier_share_pct | Percentage | Largest individual supplier allocation |
| inventory_risk | 0–100 | Inventory coverage vulnerability |
| concentration_risk | 0–100 | Normalized supplier concentration risk |
| risk_adjusted_procurement_value_usd | USD | Procurement value weighted by supplier risk |
| risk_adjusted_demand_value_usd | USD | Monthly demand value weighted by product risk |

Risk-adjusted monetary indicators are exposure measures.

They are not expected losses or probability-weighted
financial forecasts.

### 7.2 Risk Classification

| Risk Level | Score Interval |
|---|---|
| Low | 0 to below 25 |
| Moderate | 25 to below 50 |
| High | 50 to below 75 |
| Critical | 75 to 100 |

### 7.3 Disruption Simulation Variables

| Variable | Unit | Definition |
|---|---|---|
| scenario_demand_units | Units | Demand adjusted for duration and demand surge |
| affected_share | Proportion | Supplier allocation exposed to disruption |
| supply_loss_units | Units | Modelled reduction in available supply |
| remaining_supply_units | Units | Supply remaining after disruption |
| available_inventory_units | Units | Inventory available for scenario fulfilment |
| pre_mitigation_shortage_units | Units | Shortage before mitigation |
| alternative_recovery_units | Units | Supply recovered through alternative sourcing |
| emergency_recovery_units | Units | Supply recovered through emergency procurement |
| total_recovered_units | Units | Combined recovered supply |
| final_shortage_units | Units | Shortage remaining after mitigation |
| fulfilled_units | Units | Scenario demand fulfilled |
| fulfilment_rate_pct | Percentage | Proportion of scenario demand fulfilled |
| revenue_exposure_usd | USD | Selling value associated with unfulfilled demand |
| lost_contribution_margin_usd | USD | Contribution margin associated with unfulfilled demand |
| mitigation_cost_usd | USD | Incremental mitigation expenditure |
| total_economic_impact_usd | USD | Lost contribution margin plus mitigation expenditure |
| net_mitigation_benefit_usd | USD | Economic improvement relative to no mitigation |

### 7.4 Predictive Analytics Variables

| Variable | Unit / Domain | Definition |
|---|---|---|
| disruption_probability | 0–1 | Estimated model disruption probability |
| predicted_disruption | 0/1 | Classification using the selected threshold |
| predicted_risk_level | Category | Probability-based review risk category |
| recommended_action | Text | Suggested human review action |
| prediction_partition | Category | Model evaluation partition |
| prediction_correct | Boolean/Binary | Indicates agreement between prediction and observed outcome |

### 7.5 Decision Intelligence Variables

| Variable | Unit / Domain | Definition |
|---|---|---|
| economic_score | 0–100 | Normalized economic performance |
| shortage_score | 0–100 | Normalized shortage performance |
| critical_continuity_score | 0–100 | Normalized critical product continuity performance |
| continuity_score | 0–100 | Combined continuity performance |
| decision_score | 0–100 | Weighted composite strategy score |
| decision_rank | Integer | Relative strategy ranking |

Decision scores are conditional on the selected scenario,
available strategies and management preference weights.

---

## 8. Processed Analytical Data Inventory

Processed outputs are stored in:

`data/processed/`

### 8.1 Data Engineering Outputs

| File | Purpose |
|---|---|
| data_validation_report.csv | Source data validation evidence |
| dataset_summary.json | Synthetic dataset summary |
| database_validation.csv | Database validation evidence |
| executive_kpis.csv | Enterprise performance indicators |
| database_catalog.csv | Database object inventory |
| database_summary.json | Database construction summary |

### 8.2 Risk Assessment Outputs

| File | Purpose |
|---|---|
| supplier_risk_assessment.csv | Supplier vulnerability register |
| product_risk_assessment.csv | Product vulnerability register |
| country_risk_assessment.csv | Geographic risk assessment |
| risk_dimension_analysis.csv | Risk dimension contributions |
| risk_distribution.csv | Risk classification distribution |
| risk_validation_report.csv | Risk engine validation evidence |
| risk_assessment_summary.json | Risk assessment summary |

### 8.3 Disruption Simulation Outputs

| File | Purpose |
|---|---|
| simulation_scenario_summary.csv | Scenario-level results |
| simulation_product_details.csv | Product-level simulation results |
| simulation_strategy_comparison.csv | Mitigation strategy comparisons |
| simulation_recommendations.csv | Scenario strategy recommendations |
| simulation_validation_report.csv | Simulation validation evidence |
| simulation_summary.json | Simulation execution summary |

### 8.4 Predictive Analytics Outputs

| File | Purpose |
|---|---|
| ml_model_performance.csv | Model evaluation metrics |
| ml_feature_importance.csv | Permutation feature importance |
| ml_roc_curves.csv | ROC curve coordinates |
| ml_precision_recall_curves.csv | Precision-recall curve coordinates |
| ml_calibration_curves.csv | Probability calibration results |
| ml_shipment_predictions.csv | Held-out shipment predictions |
| ml_risk_distribution.csv | Predicted risk distribution |
| ml_review_capacity.csv | Review capacity assessment |
| ml_data_partitions.csv | Chronological partition metadata |
| ml_validation_report.csv | Predictive validation evidence |
| ml_model_summary.json | Model development summary |

---

## 9. Data Lineage

| Processing Stage | Input | Output |
|---|---|---|
| Synthetic generation | Fixed seed and generation rules | Six raw CSV datasets |
| Database construction | Raw CSV datasets | DuckDB tables and analytical views |
| Risk assessment | Supplier, country, product, contract and inventory data | Risk assessment registers |
| Disruption simulation | Product demand, contracts, suppliers and inventory | Operational and financial scenario results |
| Predictive modelling | Pre-shipment predictors and disruption target | Model artifacts and prediction registers |
| Decision intelligence | Scenario results and management preferences | Ranked mitigation strategies |
| Dashboard presentation | SQL views and processed outputs | Interactive analytical dashboards |

---

## 10. Data Quality and Governance

### 10.1 Validation Framework

The recorded analytical pipeline validation results are:

| Component | Passed Controls |
|---|---:|
| Synthetic data generation | 30 |
| Database construction | 37 |
| Risk assessment | 20 |
| Disruption simulation | 208 |
| Predictive analytics | 33 |
| **Total** | **328** |

An additional 115 independent automated tests passed
during the recorded pytest execution.

These validation results demonstrate internal consistency
for the tested components.

They do not establish external data accuracy or
production readiness.

### 10.2 Data Governance Principles

- Maintain reproducible source generation.
- Preserve consistent attribute naming.
- Validate identifiers and logical relationships.
- Document units and measurement scales.
- Distinguish source and derived attributes.
- Prevent predictive target leakage.
- Document modelling assumptions.
- Maintain transparent analytical lineage.
- Avoid presenting synthetic findings as real observations.

### 10.3 Data Privacy

The project uses synthetic business data.

The dataset is not intended to contain actual patient records,
personal health information or confidential commercial transactions.

---

## 11. Data Limitations

- All source data are synthetic.
- Country risk indicators are illustrative.
- Supplier performance characteristics are simulated.
- Product criticality is not clinically validated.
- Transportation modes are simplified.
- Contract allocations do not establish actual supplier capacity.
- Inventory replenishment is independent of shipment receipts.
- Disruption labels follow synthetic generation rules.
- Financial values are illustrative.
- Logical data types may differ from physical database types.
- External data validation has not been performed.

---

## 12. Related Documentation

- [Project README](../README.md)
- [Technical Architecture](ARCHITECTURE.md)
- [Analytical Methodology](METHODOLOGY.md)
- [Machine Learning Model Card](MODEL_CARD.md)
- [Validation Report](VALIDATION_REPORT.md)
- [User Guide](USER_GUIDE.md)
- [Project Limitations](LIMITATIONS.md)

---

**CHENQO PharmaRisk Intelligence**

*Turning Data into Tomorrow*
