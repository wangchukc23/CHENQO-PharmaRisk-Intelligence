
# Changelog

All notable changes to CHENQO PharmaRisk Intelligence are documented in this file.

The project follows Semantic Versioning (MAJOR.MINOR.PATCH).

## [1.0.0] - 2026-12-22

### Initial Version

The initial version introduces an integrated pharmaceutical supply chain risk intelligence and decision support platform combining data engineering, mathematical modelling, machine learning, disruption simulation, financial analytics, and interactive business intelligence.

### Added

#### Data Engineering and Database

- Reproducible synthetic dataset generation using a fixed random seed.
- 16,092 synthetic business records across six relational entities.
- DuckDB analytical database with six business tables.
- Ten analytical SQL views.
- Automated schema, relational integrity, and data quality validation.
- Supplier, product, shipment, contract, country, and inventory analytics.

#### Mathematical Risk Intelligence

- Pharmaceutical Supply Chain Vulnerability Index (PSCVI).
- Six-dimensional supplier vulnerability assessment.
- Five-dimensional product vulnerability assessment.
- Geographic procurement exposure analysis.
- Supplier concentration assessment using the Herfindahl-Hirschman Index.
- Inventory vulnerability and safety stock analysis.
- Risk classification and management recommendations.

#### Disruption Simulation

- Six pharmaceutical supply chain disruption scenarios.
- Four configurable mitigation strategies.
- Twenty-four scenario-strategy combinations.
- 1,440 product-level scenario evaluations.
- Supply shortage and recovery estimation.
- Financial impact and mitigation cost analysis.
- Multi-criteria strategic decision support.

#### Predictive Analytics

- Logistic Regression classification model.
- Random Forest classification model.
- Chronological training, validation, and testing.
- Validation-based classification threshold selection.
- Champion model selection using average precision.
- ROC and precision-recall curve analysis.
- Probability calibration assessment.
- Permutation feature importance.
- Risk-based shipment prioritization.
- Shipment review capacity analysis.

#### Interactive Business Intelligence

- Executive Command Center.
- Global Risk Intelligence.
- Supplier and Product Intelligence.
- Disruption Scenario Laboratory.
- Predictive Intelligence.
- Financial and Decision Intelligence.
- Interactive mitigation strategy decision matrix.
- Consistent CHENQO visual branding.
- Downloadable analytical tables.

#### Executive Reporting

- Comprehensive executive Markdown report.
- Professional 31-page executive PDF report.
- Executive Excel workbook containing 25 worksheets.
- Twenty-one analytical evidence tables.
- Eighteen executive analytical charts.
- Eight dashboard screenshots.
- Management recommendations and implementation roadmap.
- Automated report generation and technical validation.
- SHA-256 source integrity verification.

#### Testing and Quality Assurance

- 30 synthetic dataset validation controls passed.
- 37 database validation controls passed.
- 20 mathematical risk assessment controls passed.
- 208 disruption simulation validation controls passed.
- 33 predictive analytics validation controls passed.
- 115 independent automated tests passed.
- 210 executive Markdown validation controls passed.
- 64 executive PDF validation controls passed.
- 117 executive Excel validation controls passed.
- GitHub Actions continuous integration workflow configured.

#### Technical Documentation

- Comprehensive project README.
- System architecture documentation.
- Analytical methodology documentation.
- Complete data dictionary.
- Machine learning model card.
- Technical validation report.
- Application user guide.
- Analytical limitations and responsible-use documentation.
- Eight Mermaid architectural and analytical diagrams.
- Dataset documentation.
- Academic citation metadata through CITATION.cff.

### Validation Summary

| Validation Component | Passed |
|---|---:|
| Analytical pipeline controls | 328 |
| Independent automated tests | 115 |
| Executive Markdown controls | 210 |
| Executive PDF controls | 64 |
| Executive Excel controls | 117 |
| Total recorded passed checks | 834 |

The recorded validation checks may overlap in coverage and should not be interpreted as 834 unique tests.

### Security and Reproducibility

- Virtual environments excluded from version control.
- Credentials and sensitive configuration files excluded.
- Generated database and model binaries excluded.
- Reproducible analytical pipeline.
- Version-pinned Python dependencies.
- Automated testing workflow.
- Source evidence fingerprint verification.

### Known Limitations

- All analytical datasets are synthetic.
- Risk weights and classification thresholds are illustrative.
- Disruption recovery assumptions are simplified.
- Supplier capacity constraints are not fully modelled.
- Inventory generation is independent of historical shipment receipts.
- Predictive models demonstrate modest discrimination.
- Financial estimates represent simulated outcomes.
- External operational validation has not been conducted.
- Production readiness has not been established.
- Remote continuous integration execution remains unverified.
- Independent cross-format report validation remains pending.
- Excel formula recalculation has not been independently verified.

### Planned Enhancements

- Integration with publicly available pharmaceutical supply chain data.
- Capacity-constrained supplier allocation optimization.
- Monte Carlo uncertainty analysis.
- Reinforcement learning for adaptive sourcing decisions.
- Advanced explainable artificial intelligence.
- Real-time disruption monitoring.
- Automated analytical pipeline orchestration.
- External predictive model validation.
- Cloud deployment and operational monitoring.

---

## Versioning Policy

The project follows Semantic Versioning:

- MAJOR: Significant architectural or analytical changes.
- MINOR: New features and backward-compatible improvements.
- PATCH: Bug fixes, documentation updates, and minor corrections.

---

## Project Information

- Project: CHENQO PharmaRisk Intelligence
- Version: 1.0.0
- Author: Cheki Wangchuk
- Initial version date: December 22, 2026
- Data classification: Synthetic demonstration data
- Repository: https://github.com/wangchukc23/CHENQO-PharmaRisk-Intelligence

---

**CHENQO — Turning Data into Tomorrow**

Copyright © 2026 Cheki Wangchuk.
All rights reserved in the author's original contributions.
