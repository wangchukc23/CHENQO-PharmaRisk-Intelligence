
"""
CHENQO PharmaRisk Intelligence

Stage 09F.5
Automated Executive Markdown Report Generation

Author: Cheki Wangchuk
Version: 1.0.0

Purpose:
    Generate a professional executive business intelligence
    report using reconciled analytical evidence.

Classification:
    Synthetic demonstration and research.
"""

from pathlib import Path
from datetime import datetime
import hashlib
import json
import re
import shutil

import pandas as pd


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

REPORT_DIR = ROOT / "reports" / "executive"

TABLE_DIR = REPORT_DIR / "tables"

CHART_DIR = REPORT_DIR / "charts"

EVIDENCE_DIR = REPORT_DIR / "evidence"

OUTPUT = REPORT_DIR / "EXECUTIVE_REPORT.md"

RUN_ID = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

ARCHIVE = (
    ROOT
    / "reports"
    / "validation"
    / f"Stage09F5_{RUN_ID}"
)

ARCHIVE.mkdir(parents=True, exist_ok=True)

CHECKS = []

SOURCE_HASHES = {}

SECTIONS = []


# ============================================================
# 2. SUPPORTING FUNCTIONS
# ============================================================

def check(control, passed, details=""):

    status = "PASS" if bool(passed) else "FAIL"

    CHECKS.append({
        "control": control,
        "status": status,
        "details": str(details),
    })

    print(f"[{status}] {control}")

    if details:
        print(f"       {details}")


def sha256(path):

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()


def register_source(path):

    if not path.is_file():
        raise FileNotFoundError(path)

    if path not in SOURCE_HASHES:
        SOURCE_HASHES[path] = sha256(path)


def load_json(filename):

    path = EVIDENCE_DIR / filename

    register_source(path)

    with path.open(
        encoding="utf-8-sig"
    ) as file:

        return json.load(file)


def load_table(filename):

    path = TABLE_DIR / filename

    register_source(path)

    return pd.read_csv(path)


def number(value):

    return f"{float(value):,.0f}"


def decimal(value):

    return f"{float(value):,.2f}"


def percent(value):

    return f"{float(value):.2f}%"


def money(value):

    value = float(value)

    if abs(value) >= 1e9:
        return f"${value / 1e9:,.3f} billion"

    if abs(value) >= 1e6:
        return f"${value / 1e6:,.2f} million"

    return f"${value:,.2f}"


def share(numerator, denominator):

    if denominator == 0:
        return 0.0

    return numerator / denominator * 100


def escape_cell(value):

    return (
        str(value)
        .replace("|", r"\|")
        .replace("\n", " ")
    )


def markdown_table(headers, rows):

    lines = [
        "| "
        + " | ".join(
            escape_cell(value)
            for value in headers
        )
        + " |",

        "| "
        + " | ".join(
            "---" for _ in headers
        )
        + " |",
    ]

    for row in rows:

        lines.append(
            "| "
            + " | ".join(
                escape_cell(value)
                for value in row
            )
            + " |"
        )

    return "\n".join(lines)


def add(text):

    SECTIONS.append(text.strip())


def chart(filename, caption):

    path = CHART_DIR / filename

    register_source(path)

    add(
        f"![{caption}](charts/{filename})\n\n"
        f"*{caption}. "
        f"Source: reconciled synthetic analytical evidence.*"
    )


def risk_level(score):

    if score < 25:
        return "Low"

    if score < 50:
        return "Moderate"

    if score < 75:
        return "High"

    return "Critical"


# ============================================================
# 3. EVIDENCE READINESS
# ============================================================

def validate_readiness():

    evidence_summary = load_json(
        "evidence_summary.json"
    )

    chart_summary = load_json(
        "chart_summary.json"
    )

    check(
        "Evidence extraction validation",
        evidence_summary.get(
            "technical_validation_passed"
        ) is True,
    )

    check(
        "Chart generation validation",
        chart_summary.get(
            "technical_validation_passed"
        ) is True,
    )

    check(
        "Published analytical tables",
        evidence_summary.get(
            "tables_published"
        ) == 21,
    )

    check(
        "Published executive charts",
        chart_summary.get(
            "published_charts"
        ) == 18,
    )

    manifest_path = (
        EVIDENCE_DIR / "source_manifest.csv"
    )

    register_source(manifest_path)

    manifest = pd.read_csv(manifest_path)

    for _, row in manifest.iterrows():

        path = ROOT / row["relative_path"]

        register_source(path)

        check(
            f"Original source fingerprint: {path.name}",
            SOURCE_HASHES[path] == row["sha256"],
        )

    inventory_path = (
        EVIDENCE_DIR / "chart_inventory.csv"
    )

    register_source(inventory_path)

    inventory = pd.read_csv(inventory_path)

    for _, row in inventory.iterrows():

        path = CHART_DIR / row["filename"]

        register_source(path)

        check(
            f"Chart fingerprint: {path.name}",
            SOURCE_HASHES[path] == row["sha256"],
        )

    if any(
        item["status"] == "FAIL"
        for item in CHECKS
    ):

        raise RuntimeError(
            "Executive reporting readiness failed."
        )

    return evidence_summary, chart_summary


# ============================================================
# 4. COVER PAGE
# ============================================================

def build_cover():

    add("""
# CHENQO PharmaRisk Intelligence

## Pharmaceutical Supply Chain Risk and Resilience Assessment

### Executive Business Intelligence Report

**Turning Data into Tomorrow**

---

| Report information | Details |
|---|---|
| Prepared by | Cheki Wangchuk |
| Report version | 1.0.0 |
| Report type | Executive Business Intelligence |
| Intended audience | Board members, executives and risk committees |
| Analytical scope | Pharmaceutical procurement and supply continuity |
| Data classification | Synthetic demonstration data |
| Reporting currency | USD |

> **Important disclosure:** This report evaluates a fictional
> pharmaceutical supply chain using synthetic data. It is a
> research and professional portfolio demonstration, not an
> assessment of an actual pharmaceutical enterprise.

---
""")

    add(
        f"**Report generated:** "
        f"{datetime.now():%d %B %Y}"
    )

    add("""
## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Business Context](#2-business-context)
3. [Enterprise Performance](#3-enterprise-performance)
4. [Geographic Exposure](#4-geographic-exposure)
5. [Supplier Vulnerability](#5-supplier-vulnerability)
6. [Product and Inventory Vulnerability](#6-product-and-inventory-vulnerability)
7. [Financial Exposure](#7-financial-exposure)
8. [Disruption Scenario Analysis](#8-disruption-scenario-analysis)
9. [Mitigation Strategy Effectiveness](#9-mitigation-strategy-effectiveness)
10. [Predictive Intelligence](#10-predictive-intelligence)
11. [Risk Dimension Analysis](#11-risk-dimension-analysis)
12. [Strategic Recommendations](#12-strategic-recommendations)
13. [Implementation Roadmap](#13-implementation-roadmap)
14. [Validation and Governance](#14-validation-and-governance)
15. [Limitations and Responsible Use](#15-limitations-and-responsible-use)
16. [Executive Conclusion](#16-executive-conclusion)

---
""")


# ============================================================
# 5. EXECUTIVE SUMMARY
# ============================================================

def build_summary(findings):

    enterprise = findings["enterprise"]

    risk = findings["risk"]

    geographic = findings["geographic"]

    simulation = findings["simulation"]

    financial = findings["financial"]

    add(f"""
## 1. Executive Summary

The CHENQO PharmaRisk Intelligence assessment evaluates
operational performance, procurement dependencies,
supplier vulnerability, inventory availability,
financial exposure and disruption resilience across a
synthetic pharmaceutical supply chain.

The assessment covers
**{number(enterprise['total_suppliers'])} suppliers**,
**{number(enterprise['total_products'])} products**,
**{number(enterprise['supplier_countries'])} countries**
and **{number(enterprise['total_shipments'])} shipments**.

Total historical procurement shipment value amounts to
**{money(enterprise['total_shipment_value_usd'])}**.

The enterprise vulnerability index is
**{decimal(risk['enterprise_risk_score'])}/100**,
classified as
**{risk_level(risk['enterprise_risk_score'])} risk**
under the project's illustrative scoring framework.

### Principal management findings

- Shipment disruption affected
  {percent(enterprise['disruption_rate_pct'])}
  of historical shipments.

- Shipment quantity fulfilment reached
  {percent(enterprise['shipment_fill_rate_pct'])},
  while on-time delivery was only
  {percent(enterprise['on_time_delivery_pct'])}.

- {number(risk['products_below_safety_stock'])}
  products were below safety stock thresholds in the
  latest inventory snapshot.

- {number(risk['products_stocked_out'])}
  products had zero closing inventory.

- The three largest sourcing countries represented
  {percent(geographic['top_three_exposure_pct'])}
  of procurement shipment value.

- Disrupted shipments represented
  {money(financial['disrupted_shipment_value_usd'])}
  in associated shipment value.

- Under the worst baseline disruption scenario,
  the lowest-economic-impact mitigation strategy
  reduced modeled economic impact by
  {money(simulation['economic_savings_usd'])}.

### Executive recommendation

Management should prioritize inventory stabilization,
supplier continuity planning, delivery reliability
and geographically diversified procurement.

Predictive intelligence should support human review
rather than autonomous procurement decisions.
""")

    chart(
        "01_enterprise_vulnerability.png",
        "Figure 1. Enterprise vulnerability index",
    )


# ============================================================
# 6. BUSINESS CONTEXT
# ============================================================

def build_context():

    add("""
## 2. Business Context

Pharmaceutical supply chains require coordinated
procurement, manufacturing inputs, transportation,
inventory management and distribution.

Supply disruptions can affect product availability,
working capital requirements, procurement expenditure
and continuity of service.

This assessment demonstrates how business intelligence,
mathematical risk modeling, machine learning and
scenario simulation can support structured management
decision-making.

### Assessment objectives

1. Evaluate enterprise operational performance.
2. Identify geographic procurement dependencies.
3. Prioritize supplier and product vulnerabilities.
4. Assess inventory continuity and shortage exposure.
5. Estimate conditional disruption consequences.
6. Compare alternative mitigation strategies.
7. Evaluate predictive shipment review capabilities.
8. Develop evidence-based management recommendations.

### Analytical approach

The platform combines relational data engineering,
descriptive analytics, weighted vulnerability scoring,
deterministic disruption simulation, supervised
machine learning and multi-criteria decision analysis.

The assessment does not establish clinical,
regulatory or operational readiness.
""")


# ============================================================
# 7. ENTERPRISE PERFORMANCE
# ============================================================

def build_enterprise(findings):

    data = findings["enterprise"]

    add("""
## 3. Enterprise Performance

### 3.1 Operational performance indicators
""")

    rows = [
        ("Suppliers", number(data["total_suppliers"])),
        ("Products", number(data["total_products"])),
        ("Supplier countries", number(data["supplier_countries"])),
        ("Total shipments", number(data["total_shipments"])),
        ("Disrupted shipments", number(data["disrupted_shipments"])),
        ("Disruption rate", percent(data["disruption_rate_pct"])),
        ("On-time delivery", percent(data["on_time_delivery_pct"])),
        ("Average delay", decimal(data["average_delay_days"]) + " days"),
        ("Ordered units", number(data["total_ordered_units"])),
        ("Received units", number(data["total_received_units"])),
        ("Shipment fill rate", percent(data["shipment_fill_rate_pct"])),
        ("Inventory shortage units", number(data["total_shortage_units"])),
        ("Shipment value", money(data["total_shipment_value_usd"])),
        ("Freight expenditure", money(data["total_freight_cost_usd"])),
    ]

    add(
        markdown_table(
            ["Performance indicator", "Result"],
            rows,
        )
    )

    add("""
### 3.2 Management interpretation

Shipment quantity fulfilment and delivery reliability
measure different aspects of operational performance.

A high shipment fill rate does not necessarily indicate
reliable delivery schedules or adequate product-level
inventory availability.

Management should therefore monitor these indicators
jointly rather than treating shipment fill rate as a
complete measure of supply chain health.
""")

    chart(
        "02_operational_performance.png",
        "Figure 2. Operational performance assessment",
    )

    chart(
        "03_monthly_disruption_trend.png",
        "Figure 3. Monthly shipment disruption trend",
    )


# ============================================================
# 8. GEOGRAPHIC EXPOSURE
# ============================================================

def build_geographic(findings):

    data = findings["geographic"]

    countries = load_table(
        "03_geographic_risk.csv"
    ).sort_values(
        "procurement_share_pct",
        ascending=False,
    )

    add(f"""
## 4. Geographic Exposure

The procurement network covers
{number(data['countries_assessed'])} countries.

**{data['largest_exposure_country']}** represents
the largest procurement dependency, accounting for
{percent(data['largest_exposure_share_pct'])}
of historical shipment value.

The three largest sourcing countries account for
{percent(data['top_three_exposure_pct'])}
of total procurement shipment value.

Within the synthetic supplier portfolio,
**{data['highest_average_risk_country']}**
has the highest average supplier vulnerability score.

### 4.1 Country exposure register
""")

    rows = []

    for _, row in countries.iterrows():

        rows.append([
            row["country_name"],
            number(row["supplier_count"]),
            percent(row["procurement_share_pct"]),
            money(row["shipment_value_usd"]),
            decimal(row["average_supplier_risk"]),
        ])

    add(
        markdown_table(
            [
                "Country",
                "Suppliers",
                "Exposure share",
                "Shipment value",
                "Average risk",
            ],
            rows,
        )
    )

    chart(
        "04_geographic_procurement_exposure.png",
        "Figure 4. Geographic procurement exposure",
    )

    chart(
        "05_geographic_risk_matrix.png",
        "Figure 5. Geographic exposure and risk matrix",
    )

    add("""
### 4.2 Management implications

Geographic procurement exposure and average supplier
risk should be evaluated separately.

Management should investigate alternative sourcing
arrangements where material procurement dependency
coincides with elevated supplier vulnerability.

Country risk findings are properties of the synthetic
dataset and must not be interpreted as assessments
of actual national risk conditions.
""")


# ============================================================
# 9. SUPPLIER VULNERABILITY
# ============================================================

def build_supplier(findings):

    risk = findings["risk"]

    total = findings["enterprise"][
        "total_suppliers"
    ]

    suppliers = load_table(
        "05_supplier_risk_register.csv"
    ).sort_values(
        "supplier_risk_score",
        ascending=False,
    )

    add(f"""
## 5. Supplier Vulnerability

The supplier assessment evaluates delivery reliability,
geographic exposure, compliance, financial stability,
quality performance and lead-time vulnerability.

The average supplier vulnerability score is
**{decimal(risk['average_supplier_risk'])}/100**.

A total of
**{number(risk['high_or_critical_suppliers'])} suppliers**
fall within the High or Critical risk categories,
representing
{percent(share(risk['high_or_critical_suppliers'], total))}
of the supplier portfolio.

The highest-ranked supplier vulnerability is
**{risk['highest_risk_supplier']}**,
with a score of
{decimal(risk['highest_supplier_risk_score'])}.

### 5.1 Priority supplier register
""")

    rows = []

    for _, row in suppliers.head(10).iterrows():

        rows.append([
            row["supplier_id"],
            row["country_name"],
            decimal(row["supplier_risk_score"]),
            row["supplier_risk_level"],
            row["primary_risk_driver"],
        ])

    add(
        markdown_table(
            [
                "Supplier",
                "Country",
                "Risk score",
                "Risk level",
                "Principal driver",
            ],
            rows,
        )
    )

    chart(
        "06_supplier_risk_distribution.png",
        "Figure 6. Supplier risk distribution",
    )

    chart(
        "08_priority_suppliers.png",
        "Figure 7. Highest-ranked supplier vulnerabilities",
    )

    add("""
### 5.2 Management implications

Priority suppliers should undergo structured reviews
of delivery performance, contractual continuity,
financial stability and compliance documentation.

Risk scores should guide review priorities rather
than automatically determine supplier termination.
""")


# ============================================================
# 10. PRODUCT AND INVENTORY VULNERABILITY
# ============================================================

def build_product(findings):

    risk = findings["risk"]

    total = findings["enterprise"][
        "total_products"
    ]

    products = load_table(
        "06_product_risk_register.csv"
    ).sort_values(
        "product_risk_score",
        ascending=False,
    )

    add(f"""
## 6. Product and Inventory Vulnerability

Product vulnerability combines supplier risk,
supplier concentration, inventory adequacy,
product criticality and cold-chain requirements.

The average product vulnerability score is
**{decimal(risk['average_product_risk'])}/100**.

High or Critical risk products account for
{percent(share(risk['high_or_critical_products'], total))}
of the product portfolio.

The highest-ranked product is
**{risk['highest_risk_product']}**,
with a vulnerability score of
{decimal(risk['highest_product_risk_score'])}.

### 6.1 Priority product register
""")

    rows = []

    for _, row in products.head(10).iterrows():

        rows.append([
            row["product_id"],
            row["criticality"],
            decimal(row["product_risk_score"]),
            row["product_risk_level"],
            row["primary_risk_driver"],
        ])

    add(
        markdown_table(
            [
                "Product",
                "Criticality",
                "Risk score",
                "Risk level",
                "Principal driver",
            ],
            rows,
        )
    )

    chart(
        "07_product_risk_distribution.png",
        "Figure 8. Product risk distribution",
    )

    chart(
        "09_priority_products.png",
        "Figure 9. Highest-ranked product vulnerabilities",
    )

    add(f"""
### 6.2 Inventory availability

The latest inventory snapshot identifies
{number(risk['products_below_safety_stock'])}
products below their safety stock thresholds,
representing
{percent(share(risk['products_below_safety_stock'], total))}
of assessed products.

Furthermore,
{number(risk['products_stocked_out'])}
products have zero closing inventory.

Inventory stabilization should be treated as an
immediate management priority, with particular
attention to critical pharmaceutical products.
""")

    chart(
        "10_inventory_vulnerability.png",
        "Figure 10. Inventory vulnerability assessment",
    )


# ============================================================
# 11. FINANCIAL EXPOSURE
# ============================================================

def build_financial(findings):

    data = findings["financial"]

    exposure = share(
        data["disrupted_shipment_value_usd"],
        data["total_procurement_value_usd"],
    )

    add(f"""
## 7. Financial Exposure

Financial exposure analysis evaluates the monetary
scale of procurement activities and disrupted
shipment transactions.

Historical procurement shipment value totals
**{money(data['total_procurement_value_usd'])}**.

Shipment value associated with disrupted transactions
amounts to
**{money(data['disrupted_shipment_value_usd'])}**,
representing {percent(exposure)} of procurement value.
""")

    add(
        markdown_table(
            ["Financial indicator", "Amount"],
            [
                (
                    "Total procurement shipment value",
                    money(data["total_procurement_value_usd"]),
                ),
                (
                    "Disrupted shipment value",
                    money(data["disrupted_shipment_value_usd"]),
                ),
                (
                    "Unreceived goods value",
                    money(data["unreceived_goods_value_usd"]),
                ),
                (
                    "Total freight expenditure",
                    money(data["total_freight_cost_usd"]),
                ),
            ],
        )
    )

    chart(
        "11_financial_exposure.png",
        "Figure 11. Procurement financial exposure",
    )

    add("""
### 7.1 Financial interpretation

These indicators describe different dimensions of
financial exposure and must not be added together
as a single loss estimate.

Disrupted shipment value is not equivalent to
realized financial loss. Unreceived goods value
also requires contractual and accounting verification
before any financial loss can be established.
""")


# ============================================================
# 12. DISRUPTION SCENARIOS
# ============================================================

def build_simulation(findings):

    data = findings["simulation"]

    scenarios = load_table(
        "15_economic_strategy_analysis.csv"
    ).sort_values(
        "baseline_impact_usd",
        ascending=False,
    )

    add(f"""
## 8. Disruption Scenario Analysis

The disruption simulation evaluates
{number(data['scenarios_assessed'])} scenarios,
{number(data['strategies_assessed'])} mitigation strategies,
{number(data['scenario_strategy_evaluations'])}
scenario-strategy combinations and
{number(data['product_level_evaluations'])}
product-level evaluations.

### 8.1 Scenario comparison

The following table compares baseline economic impact
with the lowest modeled economic impact among the
evaluated mitigation alternatives.
""")

    rows = []

    for _, row in scenarios.iterrows():

        rows.append([
            row["scenario_name"],
            row["strategy"],
            money(row["baseline_impact_usd"]),
            money(row["total_economic_impact_usd"]),
            money(row["economic_savings_usd"]),
            percent(row["fulfilment_rate_pct"]),
        ])

    add(
        markdown_table(
            [
                "Scenario",
                "Lowest-cost strategy",
                "Baseline impact",
                "Mitigated impact",
                "Impact reduction",
                "Fulfilment",
            ],
            rows,
        )
    )

    chart(
        "12_scenario_economic_impact.png",
        "Figure 12. Baseline and mitigated economic impact",
    )

    add(f"""
### 8.2 Severe disruption assessment

The worst baseline scenario is
**{data['worst_baseline_scenario']}**.

Without mitigation, its modeled economic impact is
{money(data['worst_baseline_impact_usd'])},
with {number(data['worst_baseline_shortage_units'])}
shortage units.

The lowest-economic-impact strategy is
**{data['lowest_cost_strategy']}**.

Under this strategy, modeled economic impact falls
to {money(data['mitigated_impact_usd'])}.

The resulting economic impact reduction is
{money(data['economic_savings_usd'])},
equivalent to {percent(data['economic_savings_pct'])}.

These outcomes are conditional simulation results,
not forecasts or guaranteed financial savings.
""")


# ============================================================
# 13. MITIGATION EFFECTIVENESS
# ============================================================

def build_mitigation(findings):

    data = findings["simulation"]

    shortage_reduction = (
        data["worst_baseline_shortage_units"]
        - data["mitigated_shortage_units"]
    )

    reduction_pct = share(
        shortage_reduction,
        data["worst_baseline_shortage_units"],
    )

    recommendations = load_table(
        "14_recommended_strategies.csv"
    )

    add(f"""
## 9. Mitigation Strategy Effectiveness

In the worst baseline disruption scenario,
the selected economic strategy reduces modeled
shortage quantities by
**{number(shortage_reduction)} units**,
equivalent to {percent(reduction_pct)}.

Nevertheless, residual shortages amount to
{number(data['mitigated_shortage_units'])} units,
and the modeled fulfilment rate remains
{percent(data['mitigated_fulfilment_pct'])}.

### 9.1 Economic and continuity priorities
""")

    rows = []

    for _, row in recommendations.iterrows():

        rows.append([
            row["scenario_name"],
            row["lowest_cost_strategy"],
            row["continuity_priority_strategy"],
            percent(row["continuity_fulfilment_rate_pct"]),
            number(row["continuity_shortage_units"]),
        ])

    add(
        markdown_table(
            [
                "Scenario",
                "Economic priority",
                "Continuity priority",
                "Continuity fulfilment",
                "Residual shortage units",
            ],
            rows,
        )
    )

    chart(
        "13_mitigation_shortage_reduction.png",
        "Figure 13. Mitigation shortage reduction",
    )

    chart(
        "14_scenario_fulfilment.png",
        "Figure 14. Residual supply continuity",
    )

    add("""
### 9.2 Decision implications

The strategy that minimizes economic impact may not
maximize critical product availability.

Management should explicitly consider financial
impact, residual shortages, critical pharmaceutical
availability and implementation feasibility.

The platform's multi-criteria decision framework
allows users to explore different economic and
continuity preferences.
""")


# ============================================================
# 14. PREDICTIVE INTELLIGENCE
# ============================================================

def build_predictive(findings):

    data = findings["predictive"]

    improvement = share(
        data["average_precision"]
        - data["baseline_average_precision"],
        data["baseline_average_precision"],
    )

    add(f"""
## 10. Predictive Intelligence

The predictive component evaluates machine learning
models for pre-shipment disruption classification.

The validation-selected champion model is
**{data['champion_model']}**.

Held-out evaluation covers
{number(data['test_records'])} shipment observations.

### 10.1 Champion model performance
""")

    rows = [
        ("Classification threshold", f"{data['classification_threshold']:.6f}"),
        ("Accuracy", percent(data["accuracy"] * 100)),
        ("Precision", percent(data["precision"] * 100)),
        ("Recall", percent(data["recall"] * 100)),
        ("F1-score", f"{data['f1_score']:.4f}"),
        ("ROC-AUC", f"{data['roc_auc']:.4f}"),
        ("Average precision", f"{data['average_precision']:.4f}"),
        ("Baseline average precision", f"{data['baseline_average_precision']:.4f}"),
        ("Brier score", f"{data['brier_score']:.4f}"),
    ]

    add(
        markdown_table(
            ["Evaluation metric", "Result"],
            rows,
        )
    )

    add(f"""
The model achieves a relative average precision
improvement of {percent(improvement)} over the
test-set prevalence baseline.

However, the ROC-AUC and precision indicate modest
predictive capability. The model should not be
represented as a production-ready forecasting system.
""")

    chart(
        "15_predictive_model_performance.png",
        "Figure 15. Held-out model performance",
    )

    add("""
### 10.2 Predictive feature importance

The leading features identified through permutation
importance are:
""")

    add(
        "\n".join(
            f"{index}. "
            f"{feature.replace('_', ' ').title()}"
            for index, feature in enumerate(
                data["top_features"],
                start=1,
            )
        )
    )

    chart(
        "16_predictive_feature_importance.png",
        "Figure 16. Predictive feature importance",
    )

    chart(
        "17_shipment_review_capacity.png",
        "Figure 17. Risk-based shipment review capacity",
    )

    add("""
### 10.3 Responsible deployment

Predictive outputs should be used only for
demonstration and human-reviewed prioritization.

Feature importance does not establish causal
relationships. Production deployment would require
representative real-world data, independent external
validation and appropriate operational governance.
""")


# ============================================================
# 15. RISK DIMENSION ANALYSIS
# ============================================================

def build_dimensions():

    data = load_table(
        "10_risk_dimension_analysis.csv"
    ).sort_values(
        ["model", "average_weighted_contribution"],
        ascending=[True, False],
    )

    add("""
## 11. Risk Dimension Analysis

Composite vulnerability scores combine multiple
risk dimensions using predefined illustrative weights.

Weighted contributions describe how the selected
scoring framework distributes average vulnerability
across its constituent dimensions.
""")

    rows = []

    for _, row in data.iterrows():

        rows.append([
            row["model"],
            str(row["risk_dimension"]).replace("_", " "),
            percent(row["weight"] * 100),
            decimal(row["average_raw_score"]),
            decimal(row["average_weighted_contribution"]),
        ])

    add(
        markdown_table(
            [
                "Risk model",
                "Dimension",
                "Weight",
                "Average raw score",
                "Weighted contribution",
            ],
            rows,
        )
    )

    chart(
        "18_risk_dimension_contributions.png",
        "Figure 18. Risk dimension contributions",
    )

    add("""
Risk weights represent modeling assumptions rather
than empirically calibrated causal effects.

Management should review the weighting framework
and conduct sensitivity analysis before adapting
it to operational decisions.
""")


# ============================================================
# 16. STRATEGIC RECOMMENDATIONS
# ============================================================

def build_recommendations(findings):

    risk = findings["risk"]

    add("""
## 12. Strategic Recommendations

The following recommendations translate analytical
findings into proposed management actions.

Priorities, ownership and timeframes are illustrative
and would require organizational approval.
""")

    rows = [
        [
            "P1",
            f"Review {risk['products_below_safety_stock']} "
            "products below safety stock",
            "Inventory Management",
            "0–30 days",
        ],
        [
            "P1",
            f"Prioritize {risk['products_stocked_out']} "
            "stocked-out products",
            "Supply Planning",
            "0–30 days",
        ],
        [
            "P1",
            f"Assess {risk['high_or_critical_products']} "
            "high or critical risk products",
            "Enterprise Risk Management",
            "0–30 days",
        ],
        [
            "P1",
            "Develop emergency procurement arrangements",
            "Strategic Procurement",
            "0–90 days",
        ],
        [
            "P2",
            f"Review {risk['high_or_critical_suppliers']} "
            "high or critical risk suppliers",
            "Supplier Management",
            "30–90 days",
        ],
        [
            "P2",
            "Evaluate alternative geographic sourcing",
            "Strategic Procurement",
            "90–180 days",
        ],
        [
            "P2",
            "Improve delivery reliability monitoring",
            "Logistics Management",
            "30–90 days",
        ],
        [
            "P2",
            "Review procurement and freight exposure",
            "Finance",
            "30–90 days",
        ],
        [
            "P3",
            "Validate predictive models using real-world data",
            "Data Science",
            "90–180 days",
        ],
        [
            "P3",
            "Establish risk monitoring and governance",
            "Business Intelligence",
            "90–365 days",
        ],
    ]

    add(
        markdown_table(
            [
                "Priority",
                "Recommended action",
                "Proposed owner",
                "Timeframe",
            ],
            rows,
        )
    )

    add("""
### Proposed management monitoring indicators

- Shipment disruption rate.
- On-time delivery performance.
- Product-level inventory availability.
- Number of products below safety stock.
- Number of stocked-out critical products.
- Supplier risk classification.
- Geographic procurement concentration.
- Residual shortage quantities under stress scenarios.
- Predictive review precision and disruption capture.

Quantitative improvement targets should be approved
after assessing actual operational baselines,
available resources and implementation feasibility.
""")


# ============================================================
# 17. IMPLEMENTATION ROADMAP
# ============================================================

def build_roadmap():

    add("""
## 13. Implementation Roadmap

### Phase 1 — Immediate stabilization

**Proposed timeframe: 0–30 days**

- Review product-level inventory availability.
- Prioritize critical product replenishment.
- Identify urgent supplier continuity concerns.
- Establish executive risk reporting responsibilities.

### Phase 2 — Operational resilience

**Proposed timeframe: 30–90 days**

- Develop emergency sourcing arrangements.
- Review supplier performance and contractual terms.
- Establish delivery reliability improvement plans.
- Define financial exposure monitoring procedures.

### Phase 3 — Strategic transformation

**Proposed timeframe: 90–180 days**

- Evaluate geographically diversified sourcing.
- Improve safety stock and replenishment policies.
- Assess alternative procurement capacity.
- Collect representative operational data.

### Phase 4 — Continuous improvement

**Proposed timeframe: 180–365 days**

- Establish recurring enterprise risk assessments.
- Conduct independent predictive model evaluation.
- Review scoring assumptions and scenario parameters.
- Implement approved decision governance processes.

The roadmap represents proposed management planning,
not confirmed organizational commitments.
""")


# ============================================================
# 18. VALIDATION AND GOVERNANCE
# ============================================================

def build_validation(
    evidence_summary,
    chart_summary,
):

    add("""
## 14. Validation and Governance

The executive reporting process uses reconciled
analytical evidence, controlled source access,
numerical consistency checks and SHA-256 source
fingerprints.

### 14.1 Executive reporting validation
""")

    rows = [
        [
            "Evidence extraction",
            evidence_summary["controls_assessed"],
            evidence_summary["controls_passed"],
            evidence_summary["controls_failed"],
        ],
        [
            "Chart generation",
            chart_summary["controls_assessed"],
            chart_summary["controls_passed"],
            chart_summary["controls_failed"],
        ],
    ]

    add(
        markdown_table(
            [
                "Validation stage",
                "Assessed",
                "Passed",
                "Failed",
            ],
            rows,
        )
    )

    add("""
Technical validation establishes the specific
conditions tested by the implemented controls.

It does not establish external audit certification,
clinical validity or production readiness.

Manual chart readability, GitHub rendering and
final report presentation require separate review.

### Supporting evidence

- [Executive findings](evidence/executive_findings.json)
- [Evidence extraction summary](evidence/evidence_summary.json)
- [Evidence validation controls](evidence/evidence_validation.csv)
- [Source fingerprint manifest](evidence/source_manifest.csv)
- [Chart inventory](evidence/chart_inventory.csv)
- [Chart validation controls](evidence/chart_validation.csv)
- [Chart generation summary](evidence/chart_summary.json)
""")


# ============================================================
# 19. LIMITATIONS
# ============================================================

def build_limitations():

    add("""
## 15. Limitations and Responsible Use

The interpretation of this report is subject to
the following limitations:

1. All source data are synthetic.
2. No actual pharmaceutical enterprise is evaluated.
3. Supplier and country risk values are illustrative.
4. Composite risk weights are modeling assumptions.
5. Inventory records are not dynamically reconciled
   with individual shipment receipts.
6. Supplier capacity constraints are simplified.
7. Disruption scenarios are deterministic.
8. Financial exposure is not confirmed accounting loss.
9. Simulated economic benefits are conditional estimates.
10. Predictive models have modest discrimination.
11. External validation has not been established.
12. Management recommendations require real-world
    feasibility and governance assessments.

The platform must not be used independently for
clinical decisions, regulatory determinations,
supplier termination or actual pharmaceutical
procurement authorization.
""")


# ============================================================
# 20. EXECUTIVE CONCLUSION
# ============================================================

def build_conclusion(findings):

    risk = findings["risk"]

    simulation = findings["simulation"]

    add(f"""
## 16. Executive Conclusion

The CHENQO PharmaRisk Intelligence assessment
demonstrates an integrated approach to pharmaceutical
supply chain business intelligence.

The enterprise vulnerability score of
{decimal(risk['enterprise_risk_score'])}/100
indicates
{risk_level(risk['enterprise_risk_score']).lower()}
vulnerability under the illustrative framework.

Inventory availability, delivery reliability and
geographic procurement concentration emerge as
important areas for management attention.

The disruption simulation demonstrates that
structured mitigation planning can reduce modeled
economic consequences. In the worst baseline scenario,
the lowest-economic-impact strategy produces a
conditional impact reduction of
{percent(simulation['economic_savings_pct'])}.

However, substantial residual supply vulnerability
remains after mitigation.

The predictive component demonstrates how machine
learning may support shipment review prioritization,
while its modest performance reinforces the need
for human oversight and further validation.

Overall, the project illustrates how data engineering,
business intelligence, mathematical modeling,
predictive analytics and scenario-based decision
support can be combined within a transparent
enterprise risk assessment platform.
""")


# ============================================================
# 21. APPENDIX AND REFERENCES
# ============================================================

def build_appendix():

    add("""
---

## Appendix A — Supporting Analytical Tables

The complete analytical tables supporting this
report are available below.
""")

    table_paths = sorted(
        TABLE_DIR.glob("*.csv")
    )

    check(
        "Analytical table count",
        len(table_paths) == 21,
    )

    links = []

    for path in table_paths:

        register_source(path)

        label = (
            path.stem
            .replace("_", " ")
            .title()
        )

        links.append(
            f"- [{label}](tables/{path.name})"
        )

    add("\n".join(links))

    add("""
## Appendix B — Technical Documentation

- [Project README](../../README.md)
- [System Architecture](../../documentation/ARCHITECTURE.md)
- [Analytical Methodology](../../documentation/METHODOLOGY.md)
- [Data Dictionary](../../documentation/DATA_DICTIONARY.md)
- [Predictive Model Card](../../documentation/MODEL_CARD.md)
- [Validation Report](../../documentation/VALIDATION_REPORT.md)
- [Application User Guide](../../documentation/USER_GUIDE.md)
- [Limitations](../../documentation/LIMITATIONS.md)

## Appendix C — Dashboard Gallery
""")

    screenshots = [
        (
            "01_executive_command_center.png",
            "Executive Command Center",
        ),
        (
            "02_global_risk_intelligence.png",
            "Global Risk Intelligence",
        ),
        (
            "03_supplier_intelligence.png",
            "Supplier Intelligence",
        ),
        (
            "04_product_intelligence.png",
            "Product Intelligence",
        ),
        (
            "05_disruption_scenario.png",
            "Disruption Scenario Laboratory",
        ),
        (
            "06_predictive_intelligence.png",
            "Predictive Intelligence",
        ),
        (
            "07_financial_intelligence.png",
            "Financial Intelligence",
        ),
        (
            "08_decision_strategy_matrix.png",
            "Decision Strategy Matrix",
        ),
    ]

    for filename, title in screenshots:

        path = (
            ROOT
            / "assets"
            / "screenshots"
            / filename
        )

        register_source(path)

        add(
            f"### {title}\n\n"
            f"![{title}]"
            f"(../../assets/screenshots/{filename})"
        )

    add("""
---

## About the Author

**Cheki Wangchuk**

Master of Science in Business Analytics

Bachelor of Science in Mathematics

Research and professional interests include
business intelligence, mathematical modeling,
explainable machine learning, supply chain
analytics and decision intelligence.

---

**CHENQO PharmaRisk Intelligence**

*Turning Data into Tomorrow*

End of Executive Business Intelligence Report.
""")


# ============================================================
# 22. REPORT VALIDATION
# ============================================================

def validate_report(content):

    check(
        "Report contains substantive content",
        len(content.split()) >= 1500,
        f"{len(content.split()):,} words",
    )

    for index in range(1, 17):

        check(
            f"Required report section {index}",
            bool(
                re.search(
                    rf"^## {index}\. ",
                    content,
                    flags=re.MULTILINE,
                )
            ),
        )

    references = re.findall(
        r"\[[^\]]*\]\(([^)\s]+)\)",
        content,
    )

    for reference in references:

        if reference.startswith(
            ("#", "https://", "http://")
        ):
            continue

        path = (
            REPORT_DIR / reference
        ).resolve()

        exists = path.is_file()

        check(
            f"Report reference: {reference}",
            exists,
        )

        if exists:
            register_source(path)

    chart_references = re.findall(
        r"!\[[^\]]*\]\(charts/[^)]+\)",
        content,
    )

    screenshot_references = re.findall(
        r"!\[[^\]]*\]"
        r"\(\.\./\.\./assets/screenshots/[^)]+\)",
        content,
    )

    check(
        "Executive chart references",
        len(chart_references) == 18,
    )

    check(
        "Dashboard screenshot references",
        len(screenshot_references) == 8,
    )

    check(
        "Synthetic data disclosure",
        "synthetic" in content.lower(),
    )

    check(
        "Responsible-use disclosure",
        "production-ready" in content.lower(),
    )

    for path, fingerprint in SOURCE_HASHES.items():

        check(
            f"Source unchanged: {path.name}",
            path.is_file()
            and sha256(path) == fingerprint,
        )


# ============================================================
# 23. REPORT PUBLICATION
# ============================================================

def publish(content):

    validation = pd.DataFrame(CHECKS)

    validation.to_csv(
        ARCHIVE / "report_validation.csv",
        index=False,
    )

    failures = validation[
        validation["status"] == "FAIL"
    ]

    failures.to_csv(
        ARCHIVE / "failed_controls.csv",
        index=False,
    )

    success = (
        failures.empty
        and bool(content)
    )

    if success:

        archive_report = (
            ARCHIVE / "EXECUTIVE_REPORT.md"
        )

        archive_report.write_text(
            content,
            encoding="utf-8",
        )

        shutil.copy2(
            archive_report,
            OUTPUT,
        )

    summary = {
        "project":
            "CHENQO PharmaRisk Intelligence",
        "stage": "09F.5",
        "run_id": RUN_ID,
        "report_published": success,
        "report_sections":
            16 if success else 0,
        "report_words":
            len(content.split()),
        "report_bytes":
            len(content.encode("utf-8")),
        "controls_assessed":
            len(validation),
        "controls_passed":
            int(validation["status"].eq("PASS").sum()),
        "controls_failed":
            len(failures),
        "technical_validation_passed":
            success,
        "manual_visual_review_completed":
            False,
        "github_rendering_verified":
            False,
        "archive":
            str(ARCHIVE),
    }

    summary_path = (
        ARCHIVE / "markdown_report_summary.json"
    )

    summary_path.write_text(
        json.dumps(
            summary,
            indent=4,
        ),
        encoding="utf-8",
    )

    if success:

        shutil.copy2(
            summary_path,
            EVIDENCE_DIR
            / "markdown_report_summary.json",
        )

        shutil.copy2(
            ARCHIVE / "report_validation.csv",
            EVIDENCE_DIR
            / "markdown_report_validation.csv",
        )

    print("\n" + "=" * 70)

    print("EXECUTIVE MARKDOWN REPORT COMPLETION")

    print("=" * 70)

    for key, value in summary.items():

        print(f"{key:35}: {value}")

    return 0 if success else 1


# ============================================================
# 24. MAIN EXECUTION
# ============================================================

def main():

    print("=" * 70)

    print("CHENQO PHARMARISK INTELLIGENCE")

    print("STAGE 09F.5: EXECUTIVE MARKDOWN REPORT")

    print("=" * 70)

    content = ""

    try:

        evidence_summary, chart_summary = (
            validate_readiness()
        )

        findings = load_json(
            "executive_findings.json"
        )

        build_cover()

        build_summary(findings)

        build_context()

        build_enterprise(findings)

        build_geographic(findings)

        build_supplier(findings)

        build_product(findings)

        build_financial(findings)

        build_simulation(findings)

        build_mitigation(findings)

        build_predictive(findings)

        build_dimensions()

        build_recommendations(findings)

        build_roadmap()

        build_validation(
            evidence_summary,
            chart_summary,
        )

        build_limitations()

        build_conclusion(findings)

        build_appendix()

        content = "\n\n".join(SECTIONS) + "\n"

        validate_report(content)

    except Exception as error:

        check(
            "Report generation execution",
            False,
            f"{type(error).__name__}: {error}",
        )

    return publish(content)


if __name__ == "__main__":

    raise SystemExit(main())
