
"""
CHENQO PharmaRisk Intelligence

Disruption Simulation and Financial Impact Engine

Deterministic scenario-based simulation for synthetic
pharmaceutical supply chain data.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd

@dataclass(frozen=True)
class DisruptionScenario:

    name: str
    country_code: str
    severity: float
    duration_days: int
    demand_surge: float = 0.0

    def validate(self):

        if not 0 <= self.severity <= 1:
            raise ValueError(
                "Severity must be between 0 and 1."
            )

        if not 1 <= self.duration_days <= 365:
            raise ValueError(
                "Duration must be between 1 and 365 days."
            )

        if not 0 <= self.demand_surge <= 2:
            raise ValueError(
                "Demand surge must be between 0 and 2."
            )

DEFAULT_SCENARIOS = [

    DisruptionScenario(
        "India Supply Disruption",
        "IND", 0.60, 30, 0.05
    ),

    DisruptionScenario(
        "China Export Restriction",
        "CHN", 0.80, 45, 0.10
    ),

    DisruptionScenario(
        "Germany Production Interruption",
        "DEU", 0.50, 30, 0.00
    ),

    DisruptionScenario(
        "Global Logistics Disruption",
        "ALL", 0.35, 30, 0.10
    ),

    DisruptionScenario(
        "Global Demand Surge",
        "ALL", 0.00, 60, 0.40
    ),

    DisruptionScenario(
        "Severe Global Disruption",
        "ALL", 0.70, 90, 0.25
    ),
]

STRATEGIES = {

    "No Mitigation": {
        "alternative_recovery": 0.00,
        "emergency_recovery": 0.00,
    },

    "Alternative Sourcing": {
        "alternative_recovery": 0.50,
        "emergency_recovery": 0.00,
    },

    "Emergency Procurement": {
        "alternative_recovery": 0.00,
        "emergency_recovery": 0.60,
    },

    "Combined Response": {
        "alternative_recovery": 0.50,
        "emergency_recovery": 0.60,
    },
}

ALTERNATIVE_COST_PREMIUM = 0.20
EMERGENCY_COST_PREMIUM = 0.45

def simulate_disruption(
    products,
    contracts,
    suppliers,
    scenario,
    strategy="No Mitigation",
):

    scenario.validate()

    if strategy not in STRATEGIES:
        raise ValueError("Unknown mitigation strategy.")

    if (
        scenario.country_code != "ALL"
        and scenario.country_code
        not in suppliers["country_code"].unique()
    ):
        raise ValueError("Unknown supplier country.")

    parameters = STRATEGIES[strategy]

    df = products.copy()

    contract_data = contracts.merge(
        suppliers[["supplier_id", "country_code"]],
        on="supplier_id",
        how="left",
        validate="many_to_one",
    )

    if scenario.country_code == "ALL":

        contract_data["affected"] = True

    else:

        contract_data["affected"] = (
            contract_data["country_code"]
            == scenario.country_code
        )

    contract_data["affected_share"] = np.where(
        contract_data["affected"],
        contract_data["allocation_share"],
        0.0,
    )

    exposure = (
        contract_data
        .groupby("product_id", as_index=False)
        ["affected_share"]
        .sum()
    )

    df = df.merge(
        exposure,
        on="product_id",
        how="left",
        validate="one_to_one",
    )

    df["affected_share"] = (
        df["affected_share"]
        .fillna(0)
        .clip(0, 1)
    )

    duration_factor = scenario.duration_days / 30

    # ------------------------------------------------------
    # Baseline supply and demand
    # ------------------------------------------------------

    df["baseline_demand_units"] = (
        df["monthly_demand_units"]
        * duration_factor
    ).round().astype(int)

    df["baseline_supply_units"] = (
        df["baseline_demand_units"]
    )

    df["scenario_demand_units"] = (
        df["baseline_demand_units"]
        * (1 + scenario.demand_surge)
    ).round().astype(int)

    df["supply_loss_units"] = (
        df["baseline_supply_units"]
        * df["affected_share"]
        * scenario.severity
    ).round().astype(int)

    df["remaining_supply_units"] = (
        df["baseline_supply_units"]
        - df["supply_loss_units"]
    )

    df["available_inventory_units"] = (
        df["closing_stock_units"]
        .clip(lower=0)
        .astype(int)
    )

    df["baseline_shortage_units"] = (
        df["baseline_demand_units"]
        - df["baseline_supply_units"]
        - df["available_inventory_units"]
    ).clip(lower=0)

    # ------------------------------------------------------
    # Shortages before mitigation
    # ------------------------------------------------------

    df["pre_mitigation_shortage_units"] = (
        df["scenario_demand_units"]
        - df["remaining_supply_units"]
        - df["available_inventory_units"]
    ).clip(lower=0).astype(int)

    # ------------------------------------------------------
    # Alternative sourcing
    #
    # Recovery is limited by supply loss, unmet demand,
    # and an assumed unaffected-supplier recovery capacity.
    # ------------------------------------------------------

    alternative_capacity = (
        df["baseline_supply_units"]
        * (1 - df["affected_share"])
        * 0.50
    ).round().astype(int)

    potential_recovery = (
        df["supply_loss_units"]
        * parameters["alternative_recovery"]
    ).round().astype(int)

    df["alternative_recovery_units"] = np.minimum.reduce([
        potential_recovery.to_numpy(),
        alternative_capacity.to_numpy(),
        df["pre_mitigation_shortage_units"].to_numpy(),
    ]).astype(int)

    remaining_shortage = (
        df["pre_mitigation_shortage_units"]
        - df["alternative_recovery_units"]
    )

    # ------------------------------------------------------
    # Emergency procurement
    # ------------------------------------------------------

    df["emergency_recovery_units"] = (
        remaining_shortage
        * parameters["emergency_recovery"]
    ).round().astype(int)

    df["total_recovered_units"] = (
        df["alternative_recovery_units"]
        + df["emergency_recovery_units"]
    )

    df["final_shortage_units"] = (
        df["pre_mitigation_shortage_units"]
        - df["total_recovered_units"]
    ).clip(lower=0).astype(int)

    df["fulfilled_units"] = (
        df["scenario_demand_units"]
        - df["final_shortage_units"]
    )

    df["fulfilment_rate_pct"] = np.where(
        df["scenario_demand_units"] > 0,
        100 * df["fulfilled_units"]
        / df["scenario_demand_units"],
        100,
    )

    # ------------------------------------------------------
    # Financial impact
    # ------------------------------------------------------

    df["unit_margin_usd"] = (
        df["unit_selling_price_usd"]
        - df["unit_cost_usd"]
    )

    df["unmitigated_revenue_exposure_usd"] = (
        df["pre_mitigation_shortage_units"]
        * df["unit_selling_price_usd"]
    )

    df["revenue_exposure_usd"] = (
        df["final_shortage_units"]
        * df["unit_selling_price_usd"]
    )

    df["lost_contribution_margin_usd"] = (
        df["final_shortage_units"]
        * df["unit_margin_usd"]
    )

    df["alternative_premium_usd"] = (
        df["alternative_recovery_units"]
        * df["unit_cost_usd"]
        * ALTERNATIVE_COST_PREMIUM
    )

    df["emergency_premium_usd"] = (
        df["emergency_recovery_units"]
        * df["unit_cost_usd"]
        * EMERGENCY_COST_PREMIUM
    )

    df["mitigation_cost_usd"] = (
        df["alternative_premium_usd"]
        + df["emergency_premium_usd"]
    )

    df["total_economic_impact_usd"] = (
        df["lost_contribution_margin_usd"]
        + df["mitigation_cost_usd"]
    )

    df["avoided_margin_loss_usd"] = (
        df["total_recovered_units"]
        * df["unit_margin_usd"]
    )

    df["net_mitigation_benefit_usd"] = (
        df["avoided_margin_loss_usd"]
        - df["mitigation_cost_usd"]
    )

    # ------------------------------------------------------
    # Product-level priority
    # ------------------------------------------------------

    df["shortage_rate_pct"] = (
        100 * df["final_shortage_units"]
        / df["scenario_demand_units"].clip(lower=1)
    )

    df["response_priority"] = np.select(
        [
            (
                (df["criticality"] == "Critical")
                & (df["final_shortage_units"] > 0)
            ),

            df["shortage_rate_pct"] >= 20,

            df["final_shortage_units"] > 0,
        ],

        [
            "Urgent",
            "High",
            "Moderate",
        ],

        default="Routine",
    )

    df["scenario_name"] = scenario.name
    df["scenario_country"] = scenario.country_code
    df["severity"] = scenario.severity
    df["duration_days"] = scenario.duration_days
    df["demand_surge"] = scenario.demand_surge
    df["strategy"] = strategy

    monetary_columns = [
        column for column in df.columns
        if column.endswith("_usd")
    ]

    df[monetary_columns] = (
        df[monetary_columns].round(2)
    )

    return df.sort_values(
        "total_economic_impact_usd",
        ascending=False,
    ).reset_index(drop=True)

def summarize_simulation(results):

    demand = int(
        results["scenario_demand_units"].sum()
    )

    fulfilled = int(
        results["fulfilled_units"].sum()
    )

    return {

        "scenario_name": results.iloc[0]["scenario_name"],

        "scenario_country": results.iloc[0]["scenario_country"],

        "strategy": results.iloc[0]["strategy"],

        "severity": float(
            results.iloc[0]["severity"]
        ),

        "duration_days": int(
            results.iloc[0]["duration_days"]
        ),

        "demand_surge": float(
            results.iloc[0]["demand_surge"]
        ),

        "products_assessed": len(results),

        "affected_products": int(
            (results["supply_loss_units"] > 0).sum()
        ),

        "products_with_shortages": int(
            (results["final_shortage_units"] > 0).sum()
        ),

        "critical_products_with_shortages": int(
            (
                (results["criticality"] == "Critical")
                & (results["final_shortage_units"] > 0)
            ).sum()
        ),

        "scenario_demand_units": demand,

        "supply_loss_units": int(
            results["supply_loss_units"].sum()
        ),

        "pre_mitigation_shortage_units": int(
            results["pre_mitigation_shortage_units"].sum()
        ),

        "recovered_units": int(
            results["total_recovered_units"].sum()
        ),

        "final_shortage_units": int(
            results["final_shortage_units"].sum()
        ),

        "fulfilment_rate_pct": round(
            100 * fulfilled / max(demand, 1),
            2,
        ),

        "revenue_exposure_usd": round(
            float(
                results["revenue_exposure_usd"].sum()
            ), 2
        ),

        "lost_contribution_margin_usd": round(
            float(
                results[
                    "lost_contribution_margin_usd"
                ].sum()
            ), 2
        ),

        "mitigation_cost_usd": round(
            float(
                results["mitigation_cost_usd"].sum()
            ), 2
        ),

        "total_economic_impact_usd": round(
            float(
                results[
                    "total_economic_impact_usd"
                ].sum()
            ), 2
        ),

        "net_mitigation_benefit_usd": round(
            float(
                results[
                    "net_mitigation_benefit_usd"
                ].sum()
            ), 2
        ),
    }