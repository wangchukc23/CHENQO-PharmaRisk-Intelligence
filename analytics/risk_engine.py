
"""
CHENQO PharmaRisk Intelligence

Pharmaceutical Supply Chain Vulnerability Index (PSCVI)

An illustrative multi-dimensional risk assessment framework
for synthetic pharmaceutical supply chain data.
"""

import numpy as np
import pandas as pd


SUPPLIER_WEIGHTS = {
    "delivery_risk": 0.25,
    "geographic_risk": 0.20,
    "compliance_risk": 0.20,
    "financial_risk": 0.15,
    "quality_risk": 0.10,
    "lead_time_risk": 0.10,
}

PRODUCT_WEIGHTS = {
    "supplier_risk": 0.30,
    "concentration_risk": 0.20,
    "inventory_risk": 0.25,
    "criticality_risk": 0.15,
    "cold_chain_risk": 0.10,
}

CRITICALITY_SCORES = {
    "Standard": 25,
    "Essential": 60,
    "Critical": 100,
}


def classify_risk(score):
    """Convert a numerical score into a risk category."""

    if score < 25:
        return "Low"

    if score < 50:
        return "Moderate"

    if score < 75:
        return "High"

    return "Critical"


def validate_weights(weights):

    if not np.isclose(sum(weights.values()), 1.0):
        raise ValueError("Risk weights must sum to 1.")

    if any(weight < 0 for weight in weights.values()):
        raise ValueError("Negative risk weights detected.")


def calculate_supplier_risk(suppliers):
    """Calculate multi-dimensional supplier vulnerability."""

    validate_weights(SUPPLIER_WEIGHTS)

    df = suppliers.copy()

    df["delivery_risk"] = (
        (1 - df["on_time_delivery_rate"]) / 0.30 * 100
    ).clip(0, 100)

    df["geographic_risk"] = (
        df["country_risk_score"]
    ).clip(0, 100)

    df["compliance_risk"] = (
        100 - df["compliance_score"]
    ).clip(0, 100)

    df["financial_risk"] = (
        100 - df["financial_stability_score"]
    ).clip(0, 100)

    df["quality_risk"] = (
        (1 - df["quality_acceptance_rate"]) / 0.10 * 100
    ).clip(0, 100)

    df["lead_time_risk"] = (
        (df["average_lead_time_days"] - 7)
        / (60 - 7) * 100
    ).clip(0, 100)

    contribution_columns = []

    for dimension, weight in SUPPLIER_WEIGHTS.items():

        column = f"{dimension}_contribution"

        df[column] = df[dimension] * weight

        contribution_columns.append(column)

    df["supplier_risk_score"] = (
        df[contribution_columns]
        .sum(axis=1)
        .round(2)
    )

    df["supplier_risk_level"] = (
        df["supplier_risk_score"]
        .apply(classify_risk)
    )

    df["primary_risk_driver"] = (
        df[contribution_columns]
        .idxmax(axis=1)
        .str.replace("_contribution", "", regex=False)
        .str.replace("_", " ")
        .str.title()
    )

    df["risk_adjusted_procurement_value_usd"] = (
        df["shipment_value_usd"]
        * df["supplier_risk_score"] / 100
    ).round(2)

    return df.sort_values(
        "supplier_risk_score",
        ascending=False,
    ).reset_index(drop=True)


def calculate_product_risk(
    products,
    contracts,
    supplier_risk,
    latest_inventory,
):
    """Calculate product-level pharmaceutical vulnerability."""

    validate_weights(PRODUCT_WEIGHTS)

    contract_risk = contracts.merge(
        supplier_risk[
            ["supplier_id", "supplier_risk_score"]
        ],
        on="supplier_id",
        how="left",
        validate="many_to_one",
    )

    if contract_risk["supplier_risk_score"].isna().any():
        raise ValueError("Unmatched supplier risk records.")

    contract_risk["weighted_risk"] = (
        contract_risk["allocation_share"]
        * contract_risk["supplier_risk_score"]
    )

    weighted_supplier_risk = (
        contract_risk
        .groupby("product_id", as_index=False)
        ["weighted_risk"]
        .sum()
        .rename(columns={
            "weighted_risk": "supplier_risk"
        })
    )

    inventory_columns = [
        "product_id",
        "closing_stock_units",
        "days_of_inventory",
        "shortage_units",
        "inventory_status",
    ]

    df = products.merge(
        weighted_supplier_risk,
        on="product_id",
        validate="one_to_one",
    )

    df = df.merge(
        latest_inventory[inventory_columns],
        on="product_id",
        validate="one_to_one",
    )

    df["concentration_risk"] = (
        (df["supplier_hhi"] - 1 / 3)
        / (1 - 1 / 3) * 100
    ).clip(0, 100)

    df["inventory_risk"] = (
        100 * (
            1 - df["days_of_inventory"]
            / df["safety_stock_days"]
        )
    ).clip(0, 100)

    df["criticality_risk"] = (
        df["criticality"]
        .map(CRITICALITY_SCORES)
    )

    df["cold_chain_risk"] = (
        df["cold_chain_required"] * 100
    )

    contribution_columns = []

    for dimension, weight in PRODUCT_WEIGHTS.items():

        column = f"{dimension}_contribution"

        df[column] = df[dimension] * weight

        contribution_columns.append(column)

    df["product_risk_score"] = (
        df[contribution_columns]
        .sum(axis=1)
        .round(2)
    )

    df["product_risk_level"] = (
        df["product_risk_score"]
        .apply(classify_risk)
    )

    df["primary_risk_driver"] = (
        df[contribution_columns]
        .idxmax(axis=1)
        .str.replace("_contribution", "", regex=False)
        .str.replace("_", " ")
        .str.title()
    )

    df["monthly_demand_value_usd"] = (
        df["monthly_demand_units"]
        * df["unit_cost_usd"]
    ).round(2)

    df["risk_adjusted_demand_value_usd"] = (
        df["monthly_demand_value_usd"]
        * df["product_risk_score"] / 100
    ).round(2)

    df["recommended_action"] = df.apply(
        recommend_action,
        axis=1,
    )

    return df.sort_values(
        "product_risk_score",
        ascending=False,
    ).reset_index(drop=True)


def recommend_action(row):
    """Generate rule-based mitigation recommendations."""

    if row["closing_stock_units"] == 0:
        return "Urgent replenishment and supply review"

    if row["primary_risk_driver"] == "Inventory Risk":
        return "Increase safety stock coverage"

    if row["primary_risk_driver"] == "Concentration Risk":
        return "Diversify supplier allocation"

    if row["primary_risk_driver"] == "Supplier Risk":
        return "Review supplier performance and alternatives"

    if row["primary_risk_driver"] == "Cold Chain Risk":
        return "Strengthen temperature-controlled logistics"

    if row["primary_risk_driver"] == "Criticality Risk":
        return "Prioritize continuity planning"

    return "Continue routine monitoring"


def calculate_enterprise_risk(product_risk):
    """Calculate demand-value-weighted enterprise vulnerability."""

    values = product_risk["monthly_demand_value_usd"]

    if values.sum() <= 0:
        raise ValueError("Invalid enterprise demand value.")

    score = np.average(
        product_risk["product_risk_score"],
        weights=values,
    )

    score = round(float(score), 2)

    return {
        "enterprise_risk_score": score,
        "enterprise_risk_level": classify_risk(score),
    }
