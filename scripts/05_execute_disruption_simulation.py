
"""
CHENQO PharmaRisk Intelligence
Stage 05: Disruption Simulation and Validation
"""

from pathlib import Path
import sys
import json

import duckdb
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from simulation.disruption_engine import (
    DEFAULT_SCENARIOS,
    STRATEGIES,
    DisruptionScenario,
    simulate_disruption,
    summarize_simulation,
)

DB_PATH = ROOT / "database" / "pharmarisk.duckdb"
OUTPUT = ROOT / "data" / "processed"

OUTPUT.mkdir(parents=True, exist_ok=True)

# ==========================================================
# 1. LOAD ANALYTICAL INPUTS
# ==========================================================

with duckdb.connect(
    str(DB_PATH),
    read_only=True,
) as con:

    products = con.execute("""
        SELECT
            p.*,
            i.closing_stock_units,
            i.days_of_inventory
        FROM products p
        JOIN vw_latest_inventory i
            ON p.product_id = i.product_id
        ORDER BY p.product_id
    """).fetchdf()

    contracts = con.execute("""
        SELECT *
        FROM supply_contracts
        ORDER BY contract_id
    """).fetchdf()

    suppliers = con.execute("""
        SELECT *
        FROM suppliers
        ORDER BY supplier_id
    """).fetchdf()

# ==========================================================
# 2. VALIDATION FRAMEWORK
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

validate("Product coverage", len(products) == 60)

validate("Supplier coverage", len(suppliers) == 120)

validate("Contract coverage", len(contracts) == 180)

validate(
    "Product identifier uniqueness",
    products["product_id"].is_unique,
)

validate(
    "Contract allocation reconciliation",
    np.allclose(
        contracts.groupby("product_id")[
            "allocation_share"
        ].sum(),
        1,
    ),
)

# ==========================================================
# 3. EXECUTE ALL SCENARIOS AND STRATEGIES
# ==========================================================

scenario_summaries = []
product_results = []

for scenario in DEFAULT_SCENARIOS:

    print(f"\nScenario: {scenario.name}")

    for strategy in STRATEGIES:

        result = simulate_disruption(
            products,
            contracts,
            suppliers,
            scenario,
            strategy,
        )

        summary = summarize_simulation(result)

        scenario_summaries.append(summary)
        product_results.append(result)

        prefix = f"{scenario.name} | {strategy}"

        validate(
            f"{prefix}: product coverage",
            len(result) == 60,
        )

        validate(
            f"{prefix}: nonnegative shortages",
            (result["final_shortage_units"] >= 0).all(),
        )

        validate(
            f"{prefix}: exposure bounds",
            result["affected_share"].between(0, 1).all(),
        )

        validate(
            f"{prefix}: demand reconciliation",
            (
                result["fulfilled_units"]
                + result["final_shortage_units"]
                == result["scenario_demand_units"]
            ).all(),
        )

        validate(
            f"{prefix}: mitigation reconciliation",
            (
                result["final_shortage_units"]
                + result["total_recovered_units"]
                == result["pre_mitigation_shortage_units"]
            ).all(),
        )

        validate(
            f"{prefix}: recovery bounds",
            (
                result["total_recovered_units"]
                <= result["pre_mitigation_shortage_units"]
            ).all(),
        )

        validate(
            f"{prefix}: fulfilment bounds",
            result["fulfilment_rate_pct"]
            .between(0, 100).all(),
        )

        validate(
            f"{prefix}: economic impact reconciliation",
            np.allclose(
                result["total_economic_impact_usd"],
                result["lost_contribution_margin_usd"]
                + result["mitigation_cost_usd"],
                rtol=0,
                atol=0.01001,
            ),
        )

        print(
            f"  {strategy:<24}"
            f"Shortage: "
            f"{summary['final_shortage_units']:>10,}"
            f" | Impact: "
            f"${summary['total_economic_impact_usd']:>15,.2f}"
        )

summaries = pd.DataFrame(scenario_summaries)

details = pd.concat(
    product_results,
    ignore_index=True,
)


# ==========================================================
# 4. BASELINE COMPARISON
# ==========================================================

baseline = summaries[
    summaries["strategy"] == "No Mitigation"
][[
    "scenario_name",
    "final_shortage_units",
    "total_economic_impact_usd",
    "fulfilment_rate_pct",
]].rename(columns={

    "final_shortage_units":
        "baseline_shortage_units",

    "total_economic_impact_usd":
        "baseline_economic_impact_usd",

    "fulfilment_rate_pct":
        "baseline_fulfilment_rate_pct",
})

comparison = summaries.merge(
    baseline,
    on="scenario_name",
    validate="many_to_one",
)

comparison["shortage_reduction_units"] = (
    comparison["baseline_shortage_units"]
    - comparison["final_shortage_units"]
)

comparison["economic_impact_reduction_usd"] = (
    comparison["baseline_economic_impact_usd"]
    - comparison["total_economic_impact_usd"]
).round(2)

comparison["fulfilment_improvement_pp"] = (
    comparison["fulfilment_rate_pct"]
    - comparison["baseline_fulfilment_rate_pct"]
).round(2)

# ==========================================================
# 5. STRATEGY RECOMMENDATIONS
# ==========================================================

recommendations = []

for scenario_name, group in comparison.groupby(
    "scenario_name"
):

    economic_best = group.sort_values(
        [
            "total_economic_impact_usd",
            "final_shortage_units",
        ]
    ).iloc[0]

    continuity_best = group.sort_values(
        [
            "critical_products_with_shortages",
            "final_shortage_units",
            "total_economic_impact_usd",
        ]
    ).iloc[0]

    recommendations.append({

        "scenario_name": scenario_name,

        "lowest_cost_strategy":
            economic_best["strategy"],

        "lowest_economic_impact_usd":
            economic_best["total_economic_impact_usd"],

        "continuity_priority_strategy":
            continuity_best["strategy"],

        "continuity_fulfilment_rate_pct":
            continuity_best["fulfilment_rate_pct"],

        "continuity_shortage_units":
            continuity_best["final_shortage_units"],

        "continuity_critical_products_with_shortages":
            continuity_best[
                "critical_products_with_shortages"
            ],

        "continuity_economic_impact_usd":
            continuity_best[
                "total_economic_impact_usd"
            ],
    })

recommendations = pd.DataFrame(recommendations)

# ==========================================================
# 6. INDEPENDENT SCENARIO CHECKS
# ==========================================================

validate(
    "Scenario count",
    summaries["scenario_name"].nunique() == 6,
)

validate(
    "Strategy count",
    summaries["strategy"].nunique() == 4,
)

validate(
    "Scenario-strategy coverage",
    len(summaries) == 24,
)

validate(
    "Product-level simulation coverage",
    len(details) == 1440,
)

validate(
    "Recommendation coverage",
    len(recommendations) == 6,
)

validate(
    "Nonnegative shortage reduction",
    (comparison["shortage_reduction_units"] >= 0).all(),
)

validate(
    "Baseline mitigation cost",
    (
        summaries.loc[
            summaries["strategy"] == "No Mitigation",
            "mitigation_cost_usd",
        ] == 0
    ).all(),
)

zero_scenario = DisruptionScenario(
    "Zero Disruption Control",
    "ALL",
    0.0,
    30,
    0.0,
)

zero_result = simulate_disruption(
    products,
    contracts,
    suppliers,
    zero_scenario,
    "No Mitigation",
)

validate(
    "Zero disruption supply loss",
    zero_result["supply_loss_units"].sum() == 0,
)

validate(
    "Zero disruption shortage",
    zero_result["final_shortage_units"].sum() == 0,
)

validate(
    "Zero disruption economic impact",
    zero_result["total_economic_impact_usd"].sum() == 0,
)

validate(
    "Global alternative sourcing restriction",
    (
        details.loc[
            details["scenario_country"] == "ALL",
            "alternative_recovery_units",
        ] == 0
    ).all(),
)

# ==========================================================
# 7. EXPORT SIMULATION RESULTS
# ==========================================================

outputs = {

    "simulation_scenario_summary.csv":
        summaries,

    "simulation_product_details.csv":
        details,

    "simulation_strategy_comparison.csv":
        comparison,

    "simulation_recommendations.csv":
        recommendations,

    "simulation_validation_report.csv":
        pd.DataFrame(checks),
}

for filename, frame in outputs.items():

    frame.to_csv(
        OUTPUT / filename,
        index=False,
    )

# ==========================================================
# 8. EXECUTIVE SUMMARY
# ==========================================================

worst = summaries[
    summaries["strategy"] == "No Mitigation"
].sort_values(
    "total_economic_impact_usd",
    ascending=False,
).iloc[0]

report = {

    "project": "CHENQO PharmaRisk Intelligence",

    "model": "Deterministic Disruption Simulator",

    "data_classification": "Synthetic",

    "scenarios_evaluated": 6,

    "strategies_evaluated": 4,

    "scenario_strategy_combinations": len(summaries),

    "product_level_simulations": len(details),

    "highest_impact_scenario": str(
        worst["scenario_name"]
    ),

    "highest_unmitigated_economic_impact_usd": float(
        worst["total_economic_impact_usd"]
    ),

    "highest_impact_scenario_shortage_units": int(
        worst["final_shortage_units"]
    ),

    "validation_controls": len(checks),

    "validation_passed": sum(
        item["status"] == "PASS"
        for item in checks
    ),

    "database_access": "READ ONLY",

    "final_status": "PASS",
}

with open(
    OUTPUT / "simulation_summary.json",
    "w",
    encoding="utf-8",
) as file:

    json.dump(report, file, indent=4)

# ==========================================================
# 9. COMPLETION REPORT
# ==========================================================

print("\n" + "=" * 70)
print("CHENQO PHARMARISK INTELLIGENCE")
print("STAGE 05: DISRUPTION SIMULATION")
print("=" * 70)

print(
    f"Scenarios evaluated: "
    f"{report['scenarios_evaluated']}"
)

print(
    f"Strategies evaluated: "
    f"{report['strategies_evaluated']}"
)

print(
    f"Scenario-strategy combinations: "
    f"{report['scenario_strategy_combinations']}"
)

print(
    f"Product-level simulations: "
    f"{report['product_level_simulations']:,}"
)

print(
    f"Highest impact scenario: "
    f"{report['highest_impact_scenario']}"
)

print(
    f"Highest unmitigated economic impact: "
    f"${report['highest_unmitigated_economic_impact_usd']:,.2f}"
)

print(
    f"Highest impact scenario shortage units: "
    f"{report['highest_impact_scenario_shortage_units']:,}"
)

print(
    f"Validation controls: "
    f"{report['validation_controls']}"
)

print(
    f"Validation passed: "
    f"{report['validation_passed']}"
)

print("Database access: READ ONLY")
print("Data classification: SYNTHETIC")
print("Final status: PASS")
print("=" * 70)