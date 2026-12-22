
"""
CHENQO PharmaRisk Intelligence
Stage 04: Risk Assessment and Validation
"""

from pathlib import Path
import sys
import json

import duckdb
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from analytics.risk_engine import (
    SUPPLIER_WEIGHTS,
    PRODUCT_WEIGHTS,
    calculate_supplier_risk,
    calculate_product_risk,
    calculate_enterprise_risk,
    classify_risk,
)

DB_PATH = ROOT / "database" / "pharmarisk.duckdb"
OUTPUT = ROOT / "data" / "processed"

OUTPUT.mkdir(parents=True, exist_ok=True)

if not DB_PATH.exists():
    raise FileNotFoundError(DB_PATH)

# ==========================================================
# 1. LOAD VALIDATED ANALYTICAL DATA
# ==========================================================

with duckdb.connect(
    str(DB_PATH),
    read_only=True,
) as con:

    suppliers = con.execute("""
        SELECT *
        FROM vw_supplier_performance
        ORDER BY supplier_id
    """).fetchdf()

    products = con.execute("""
        SELECT *
        FROM vw_product_concentration
        ORDER BY product_id
    """).fetchdf()

    contracts = con.execute("""
        SELECT *
        FROM supply_contracts
        ORDER BY contract_id
    """).fetchdf()

    inventory = con.execute("""
        SELECT *
        FROM vw_latest_inventory
        ORDER BY product_id
    """).fetchdf()

# ==========================================================
# 2. EXECUTE RISK MODELS
# ==========================================================

supplier_risk = calculate_supplier_risk(suppliers)

product_risk = calculate_product_risk(
    products,
    contracts,
    supplier_risk,
    inventory,
)

enterprise = calculate_enterprise_risk(
    product_risk
)

# ==========================================================
# 3. COUNTRY RISK AGGREGATION
# ==========================================================

country_risk = (
    supplier_risk
    .groupby(
        ["country_code", "country_name", "region"],
        as_index=False,
    )
    .agg(
        supplier_count=("supplier_id", "count"),
        average_supplier_risk=(
            "supplier_risk_score", "mean"
        ),
        maximum_supplier_risk=(
            "supplier_risk_score", "max"
        ),
        shipment_value_usd=(
            "shipment_value_usd", "sum"
        ),
        risk_adjusted_procurement_value_usd=(
            "risk_adjusted_procurement_value_usd", "sum"
        ),
    )
)

country_risk["average_supplier_risk"] = (
    country_risk["average_supplier_risk"].round(2)
)

country_risk["country_supplier_risk_level"] = (
    country_risk["average_supplier_risk"]
    .apply(classify_risk)
)

country_risk["procurement_share_pct"] = (
    country_risk["shipment_value_usd"]
    / country_risk["shipment_value_usd"].sum()
    * 100
).round(2)

country_risk = country_risk.sort_values(
    "average_supplier_risk",
    ascending=False,
)

# ==========================================================
# 4. RISK DIMENSION ANALYSIS
# ==========================================================

dimension_records = []

for dimension, weight in SUPPLIER_WEIGHTS.items():

    dimension_records.append({
        "model": "Supplier Vulnerability",
        "risk_dimension": dimension,
        "weight": weight,
        "average_raw_score": round(
            supplier_risk[dimension].mean(), 2
        ),
        "average_weighted_contribution": round(
            supplier_risk[
                f"{dimension}_contribution"
            ].mean(), 4
        ),
    })

for dimension, weight in PRODUCT_WEIGHTS.items():

    dimension_records.append({
        "model": "Product Vulnerability",
        "risk_dimension": dimension,
        "weight": weight,
        "average_raw_score": round(
            product_risk[dimension].mean(), 2
        ),
        "average_weighted_contribution": round(
            product_risk[
                f"{dimension}_contribution"
            ].mean(), 4
        ),
    })

dimensions = pd.DataFrame(dimension_records)

# ==========================================================
# 5. RISK CLASSIFICATION SUMMARY
# ==========================================================

risk_levels = [
    "Low",
    "Moderate",
    "High",
    "Critical",
]

distribution = pd.DataFrame({
    "risk_level": risk_levels,

    "supplier_count": [
        int(
            (
                supplier_risk["supplier_risk_level"]
                == level
            ).sum()
        )
        for level in risk_levels
    ],

    "product_count": [
        int(
            (
                product_risk["product_risk_level"]
                == level
            ).sum()
        )
        for level in risk_levels
    ],
})

# ==========================================================
# 6. VALIDATION CONTROLS
# ==========================================================

checks = []

def validate(name, condition):

    passed = bool(condition)

    checks.append({
        "control": name,
        "status": "PASS" if passed else "FAIL",
    })

    if not passed:
        raise ValueError(f"Validation failed: {name}")

validate(
    "Supplier coverage",
    len(supplier_risk) == 120,
)

validate(
    "Product coverage",
    len(product_risk) == 60,
)

validate(
    "Supplier primary key uniqueness",
    supplier_risk["supplier_id"].is_unique,
)

validate(
    "Product primary key uniqueness",
    product_risk["product_id"].is_unique,
)

validate(
    "Supplier weight reconciliation",
    np.isclose(sum(SUPPLIER_WEIGHTS.values()), 1),
)

validate(
    "Product weight reconciliation",
    np.isclose(sum(PRODUCT_WEIGHTS.values()), 1),
)

validate(
    "Supplier risk score bounds",
    supplier_risk["supplier_risk_score"]
    .between(0, 100).all(),
)

validate(
    "Product risk score bounds",
    product_risk["product_risk_score"]
    .between(0, 100).all(),
)

validate(
    "Enterprise risk score bounds",
    0 <= enterprise["enterprise_risk_score"] <= 100,
)

validate(
    "Supplier risk score completeness",
    supplier_risk["supplier_risk_score"]
    .notna().all(),
)

validate(
    "Product risk score completeness",
    product_risk["product_risk_score"]
    .notna().all(),
)

validate(
    "Supplier classification reconciliation",
    distribution["supplier_count"].sum() == 120,
)

validate(
    "Product classification reconciliation",
    distribution["product_count"].sum() == 60,
)

validate(
    "Country supplier reconciliation",
    country_risk["supplier_count"].sum() == 120,
)

validate(
    "Supplier procurement reconciliation",
    np.isclose(
        supplier_risk["shipment_value_usd"].sum(),
        country_risk["shipment_value_usd"].sum(),
        rtol=0,
        atol=0.01,
    ),
)

validate(
    "Supplier allocation reconciliation",
    np.allclose(
        contracts.groupby("product_id")[
            "allocation_share"
        ].sum(),
        1,
    ),
)

validate(
    "Supplier contribution reconciliation",
    np.allclose(
        supplier_risk[
            [
                f"{d}_contribution"
                for d in SUPPLIER_WEIGHTS
            ]
        ].sum(axis=1),
        supplier_risk["supplier_risk_score"],
        rtol=0,
        atol=0.00501,
    ),
)

validate(
    "Product contribution reconciliation",
    np.allclose(
        product_risk[
            [
                f"{d}_contribution"
                for d in PRODUCT_WEIGHTS
            ]
        ].sum(axis=1),
        product_risk["product_risk_score"],
        rtol=0,
        atol=0.00501,
    ),
)

validate(
    "Recommendation completeness",
    product_risk["recommended_action"]
    .notna().all(),
)

validate(
    "Risk classification boundaries",
    [
        classify_risk(x)
        for x in [0, 25, 50, 75, 100]
    ] == [
        "Low",
        "Moderate",
        "High",
        "Critical",
        "Critical",
    ],
)

# ==========================================================
# 7. EXPORT ANALYTICAL RESULTS
# ==========================================================

outputs = {
    "supplier_risk_assessment.csv": supplier_risk,
    "product_risk_assessment.csv": product_risk,
    "country_risk_assessment.csv": country_risk,
    "risk_dimension_analysis.csv": dimensions,
    "risk_distribution.csv": distribution,
    "risk_validation_report.csv": pd.DataFrame(checks),
}

for filename, frame in outputs.items():

    frame.to_csv(
        OUTPUT / filename,
        index=False,
    )

# ==========================================================
# 8. GENERATE RISK SUMMARY
# ==========================================================

summary = {
    "project": "CHENQO PharmaRisk Intelligence",
    "framework": (
        "Pharmaceutical Supply Chain Vulnerability Index"
    ),
    "framework_abbreviation": "PSCVI",
    "model_version": "1.0",
    "data_classification": "Synthetic",
    "enterprise_risk_score": (
        enterprise["enterprise_risk_score"]
    ),
    "enterprise_risk_level": (
        enterprise["enterprise_risk_level"]
    ),
    "suppliers_assessed": len(supplier_risk),
    "products_assessed": len(product_risk),
    "countries_assessed": len(country_risk),

    "average_supplier_risk": round(
        float(
            supplier_risk["supplier_risk_score"].mean()
        ), 2
    ),

    "average_product_risk": round(
        float(
            product_risk["product_risk_score"].mean()
        ), 2
    ),

    "high_or_critical_suppliers": int(
        supplier_risk["supplier_risk_level"]
        .isin(["High", "Critical"]).sum()
    ),

    "high_or_critical_products": int(
        product_risk["product_risk_level"]
        .isin(["High", "Critical"]).sum()
    ),

    "products_below_safety_stock": int(
        (
            product_risk["days_of_inventory"]
            < product_risk["safety_stock_days"]
        ).sum()
    ),

    "products_stocked_out": int(
        (
            product_risk["closing_stock_units"] == 0
        ).sum()
    ),

    "highest_risk_supplier": {
        "supplier_id": str(
            supplier_risk.iloc[0]["supplier_id"]
        ),
        "risk_score": float(
            supplier_risk.iloc[0]["supplier_risk_score"]
        ),
    },

    "highest_risk_product": {
        "product_id": str(
            product_risk.iloc[0]["product_id"]
        ),
        "product_name": str(
            product_risk.iloc[0]["product_name"]
        ),
        "risk_score": float(
            product_risk.iloc[0]["product_risk_score"]
        ),
    },

    "supplier_weights": SUPPLIER_WEIGHTS,
    "product_weights": PRODUCT_WEIGHTS,
    "validation_controls": len(checks),

    "validation_passed": sum(
        c["status"] == "PASS"
        for c in checks
    ),

    "final_status": "PASS",
}

with open(
    OUTPUT / "risk_assessment_summary.json",
    "w",
    encoding="utf-8",
) as file:

    json.dump(summary, file, indent=4)

# ==========================================================
# 9. COMPLETION REPORT
# ==========================================================

print("=" * 70)
print("CHENQO PHARMARISK INTELLIGENCE")
print("STAGE 04: PHARMACEUTICAL RISK ASSESSMENT")
print("=" * 70)

print(
    "Framework: Pharmaceutical Supply Chain "
    "Vulnerability Index"
)

print("Framework version: 1.0")
print("Data classification: SYNTHETIC")
print("-" * 70)

print(
    f"Enterprise risk score: "
    f"{summary['enterprise_risk_score']}/100"
)

print(
    f"Enterprise risk level: "
    f"{summary['enterprise_risk_level']}"
)

print(
    f"Suppliers assessed: "
    f"{summary['suppliers_assessed']}"
)

print(
    f"Products assessed: "
    f"{summary['products_assessed']}"
)

print(
    f"Countries assessed: "
    f"{summary['countries_assessed']}"
)

print(
    f"Average supplier risk: "
    f"{summary['average_supplier_risk']}"
)

print(
    f"Average product risk: "
    f"{summary['average_product_risk']}"
)

print(
    f"High or critical suppliers: "
    f"{summary['high_or_critical_suppliers']}"
)

print(
    f"High or critical products: "
    f"{summary['high_or_critical_products']}"
)

print(
    f"Products below safety stock: "
    f"{summary['products_below_safety_stock']}"
)

print(
    f"Products stocked out: "
    f"{summary['products_stocked_out']}"
)

print("-" * 70)
print("RISK DISTRIBUTION")
print(distribution.to_string(index=False))

print("-" * 70)
print(
    f"Validation controls: "
    f"{summary['validation_controls']}"
)

print(
    f"Validation passed: "
    f"{summary['validation_passed']}"
)

print("Database access: READ ONLY")
print("Final status: PASS")
print("=" * 70)