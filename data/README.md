# CHENQO PharmaRisk Intelligence — Data Documentation

## Overview and classification

All datasets are programmatically generated synthetic demonstration data. No actual company transactions, confidential supplier records or patient information are used. Results are illustrative, not validated operational forecasts.

## Dataset inventory

| File in raw/ | Records | Columns |
|---|---:|---:|
| countries.csv | 12 | 7 |
| suppliers.csv | 120 | 12 |
| products.csv | 60 | 10 |
| supply_contracts.csv | 180 | 8 |
| shipments.csv | 15,000 | 19 |
| inventory.csv | 720 | 11 |
| Total | 16,092 | 67 |

## Directory structure

`raw/` contains the six original generated CSV files. `processed/` contains validation evidence, enterprise KPIs, risk registers, disruption simulations, mitigation comparisons, predictive performance and shipment prioritization outputs.

## Relationships

Countries describe geographic risk; suppliers reference countries; contracts connect suppliers and products; shipments reference contracts, suppliers and products; monthly inventory records reference products. Inventory is generated independently of shipment receipts.

## Reproducibility

The dataset generator uses random seed 42. From the project root, with the dependencies installed, execute:

```bash
python scripts/02_generate_pharma_dataset.py
python scripts/03_build_analytical_database.py
python scripts/04_execute_risk_assessment.py
python scripts/05_execute_disruption_simulation.py
python scripts/06_train_predictive_models.py
```

Regeneration replaces generated outputs; preserve existing report evidence before rerunning the pipeline.

## Quality assurance

Dataset generation passed 30 controls and database construction passed 37 controls. Checks include schema consistency, key uniqueness, referential integrity, allocation reconciliation, shipment quantities and inventory balances.

## Limitations

Geographic risk scores and supplier characteristics are illustrative. Transport modes and recovery assumptions are simplified. Inventory is not directly integrated with shipment receipts. Predictive models require external validation and financial estimates are simulated rather than realized losses.

## Supporting documentation

- [Project overview](../README.md)
- [Data dictionary](../documentation/DATA_DICTIONARY.md)
- [Methodology](../documentation/METHODOLOGY.md)
- [Validation report](../documentation/VALIDATION_REPORT.md)
- [Model card](../documentation/MODEL_CARD.md)
- [Limitations](../documentation/LIMITATIONS.md)

**CHENQO — Turning Data into Tomorrow**

Copyright © 2026 Cheki Wangchuk. All rights reserved in the author's original contributions.
