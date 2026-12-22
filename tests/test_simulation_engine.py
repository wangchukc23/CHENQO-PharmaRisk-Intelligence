
"""
Independent Disruption Simulation Tests
"""

import numpy as np
import pandas as pd
import pytest

from simulation.disruption_engine import (
    DisruptionScenario,
    simulate_disruption,
    summarize_simulation,
)


pytestmark = pytest.mark.simulation


STRATEGIES = [
    "No Mitigation",
    "Alternative Sourcing",
    "Emergency Procurement",
    "Combined Response",
]


def execute_scenario(
    inputs,
    country="IND",
    severity=0.60,
    duration=30,
    surge=0.05,
    strategy="No Mitigation",
):

    products, contracts, suppliers = inputs

    scenario = DisruptionScenario(
        name="Independent Test",
        country_code=country,
        severity=severity,
        duration_days=duration,
        demand_surge=surge,
    )

    return simulate_disruption(
        products.copy(deep=True),
        contracts.copy(deep=True),
        suppliers.copy(deep=True),
        scenario,
        strategy,
    )


def test_scenario_count(simulation_comparison):

    assert simulation_comparison[
        "scenario_name"
    ].nunique() == 6


def test_strategy_combinations(
    simulation_comparison,
):

    assert len(simulation_comparison) == 24

    assert not simulation_comparison.duplicated([
        "scenario_name",
        "strategy",
    ]).any()


def test_product_simulation_records(
    simulation_details,
):

    assert len(simulation_details) == 1440


def test_saved_economic_identity(
    simulation_comparison,
):

    expected = (
        simulation_comparison[
            "lost_contribution_margin_usd"
        ]
        + simulation_comparison[
            "mitigation_cost_usd"
        ]
    )

    assert np.allclose(
        expected,
        simulation_comparison[
            "total_economic_impact_usd"
        ],
        atol=0.05,
        rtol=0,
    )


def test_zero_disruption(simulation_inputs):

    result = execute_scenario(
        simulation_inputs,
        severity=0,
        surge=0,
    )

    assert result["supply_loss_units"].sum() == 0

    assert result[
        "final_shortage_units"
    ].sum() == 0


@pytest.mark.parametrize(
    "strategy",
    STRATEGIES,
)
def test_simulation_strategy_execution(
    simulation_inputs,
    strategy,
):

    result = execute_scenario(
        simulation_inputs,
        strategy=strategy,
    )

    assert len(result) == 60

    assert result["product_id"].is_unique

    assert result[
        "final_shortage_units"
    ].ge(0).all()

    assert result[
        "fulfilment_rate_pct"
    ].between(0, 100).all()


def test_no_mitigation_recovery(
    simulation_inputs,
):

    result = execute_scenario(
        simulation_inputs,
        strategy="No Mitigation",
    )

    assert result[
        "total_recovered_units"
    ].sum() == 0

    assert result[
        "mitigation_cost_usd"
    ].sum() == 0


def test_global_alternative_sourcing(
    simulation_inputs,
):

    result = execute_scenario(
        simulation_inputs,
        country="ALL",
        strategy="Alternative Sourcing",
    )

    assert result[
        "alternative_recovery_units"
    ].sum() == 0


@pytest.mark.parametrize(
    "strategy",
    STRATEGIES[1:],
)
def test_mitigation_shortage_reduction(
    simulation_inputs,
    strategy,
):

    baseline = execute_scenario(
        simulation_inputs
    )

    mitigated = execute_scenario(
        simulation_inputs,
        strategy=strategy,
    )

    assert (
        mitigated["final_shortage_units"].sum()
        <= baseline["final_shortage_units"].sum()
    )


def test_severity_monotonicity(
    simulation_inputs,
):

    mild = execute_scenario(
        simulation_inputs,
        severity=0.20,
    )

    severe = execute_scenario(
        simulation_inputs,
        severity=0.80,
    )

    assert (
        severe["supply_loss_units"].sum()
        >= mild["supply_loss_units"].sum()
    )

    assert (
        severe["final_shortage_units"].sum()
        >= mild["final_shortage_units"].sum()
    )


def test_demand_surge_monotonicity(
    simulation_inputs,
):

    normal = execute_scenario(
        simulation_inputs,
        surge=0,
    )

    increased = execute_scenario(
        simulation_inputs,
        surge=0.50,
    )

    assert (
        increased["scenario_demand_units"].sum()
        >= normal["scenario_demand_units"].sum()
    )


def test_simulation_reproducibility(
    simulation_inputs,
):

    first = execute_scenario(
        simulation_inputs,
        strategy="Combined Response",
    )

    second = execute_scenario(
        simulation_inputs,
        strategy="Combined Response",
    )

    pd.testing.assert_frame_equal(
        first,
        second,
    )


def test_india_combined_response(
    simulation_inputs,
):

    result = execute_scenario(
        simulation_inputs,
        strategy="Combined Response",
    )

    summary = summarize_simulation(result)

    assert summary[
        "final_shortage_units"
    ] == 21221

    assert summary[
        "fulfilment_rate_pct"
    ] == pytest.approx(
        97.43,
        abs=0.01,
        rel=0,
    )

    assert summary[
        "total_economic_impact_usd"
    ] == pytest.approx(
        2509689.51,
        abs=0.05,
        rel=0,
    )


def test_worst_baseline_impact(
    simulation_comparison,
):

    baseline = simulation_comparison[
        simulation_comparison["strategy"]
        == "No Mitigation"
    ]

    assert baseline[
        "total_economic_impact_usd"
    ].max() == pytest.approx(
        127845007.10,
        abs=0.05,
        rel=0,
    )
