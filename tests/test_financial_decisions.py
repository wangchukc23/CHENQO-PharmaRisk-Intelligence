
"""
Independent Financial and Decision Intelligence Tests
"""

import numpy as np
import pytest

from dashboards.financial import (
    calculate_financial_kpis,
    calculate_decision_matrix,
)


pytestmark = pytest.mark.financial


@pytest.fixture(scope="module")
def financial_data(db):

    return db.execute(
        "SELECT * FROM vw_financial_exposure"
    ).fetchdf()


def test_financial_product_count(financial_data):

    assert len(financial_data) == 60


def test_financial_product_uniqueness(
    financial_data,
):

    assert financial_data[
        "product_id"
    ].is_unique


def test_total_procurement(financial_data):

    result = calculate_financial_kpis(
        financial_data
    )

    assert result[
        "procurement_value"
    ] == pytest.approx(
        2935661008.77,
        abs=0.05,
        rel=0,
    )


def test_total_freight(financial_data):

    result = calculate_financial_kpis(
        financial_data
    )

    assert result[
        "freight_cost"
    ] == pytest.approx(
        52199663.80,
        abs=0.05,
        rel=0,
    )


def test_unreceived_units(financial_data):

    result = calculate_financial_kpis(
        financial_data
    )

    assert result["unreceived_units"] == 852753


def test_disrupted_value_bounds(financial_data):

    assert financial_data[
        "disrupted_shipment_value_usd"
    ].ge(0).all()

    assert (
        financial_data[
            "disrupted_shipment_value_usd"
        ]
        <= financial_data[
            "total_procurement_value_usd"
        ] + 0.01
    ).all()


def test_financial_ratios(financial_data):

    result = calculate_financial_kpis(
        financial_data
    )

    expected = (
        result["disrupted_value"]
        / result["procurement_value"]
        * 100
    )

    assert result[
        "disrupted_share_pct"
    ] == pytest.approx(expected)


@pytest.mark.parametrize(
    "weight",
    [0, 0.25, 0.50, 0.75, 1],
)
def test_decision_matrix_ranges(
    simulation_comparison,
    weight,
):

    for _, selected in (
        simulation_comparison.groupby(
            "scenario_name"
        )
    ):

        result = calculate_decision_matrix(
            selected,
            weight,
        )

        assert len(result) == 4

        assert result[
            "decision_score"
        ].between(
            -1e-9,
            100 + 1e-9,
        ).all()

        assert result[
            "decision_rank"
        ].tolist() == [1, 2, 3, 4]


def test_economic_priority(
    simulation_comparison,
):

    for _, selected in (
        simulation_comparison.groupby(
            "scenario_name"
        )
    ):

        result = calculate_decision_matrix(
            selected,
            0,
        )

        assert result.iloc[0][
            "total_economic_impact_usd"
        ] == pytest.approx(
            selected[
                "total_economic_impact_usd"
            ].min(),
            abs=0.05,
            rel=0,
        )


def test_continuity_priority(
    simulation_comparison,
):

    for _, selected in (
        simulation_comparison.groupby(
            "scenario_name"
        )
    ):

        result = calculate_decision_matrix(
            selected,
            1,
        )

        assert result.iloc[0][
            "continuity_score"
        ] == pytest.approx(
            result["continuity_score"].max()
        )


def test_composite_score_identity(
    simulation_comparison,
):

    for _, selected in (
        simulation_comparison.groupby(
            "scenario_name"
        )
    ):

        result = calculate_decision_matrix(
            selected,
            0.60,
        )

        expected = (
            0.40 * result["economic_score"]
            + 0.60 * result["continuity_score"]
        )

        assert np.allclose(
            expected,
            result["decision_score"],
        )


def test_identical_strategy_scores(
    simulation_comparison,
):

    scenario = simulation_comparison[
        "scenario_name"
    ].iloc[0]

    selected = simulation_comparison[
        simulation_comparison["scenario_name"]
        == scenario
    ].copy()

    for column in [
        "total_economic_impact_usd",
        "final_shortage_units",
        "critical_products_with_shortages",
    ]:

        selected[column] = 100

    result = calculate_decision_matrix(
        selected,
        0.50,
    )

    assert np.isfinite(
        result["decision_score"]
    ).all()

    assert result[
        "decision_score"
    ].eq(100).all()


def test_mitigation_benefit_identity(
    simulation_comparison,
):

    expected = (
        simulation_comparison[
            "baseline_economic_impact_usd"
        ]
        - simulation_comparison[
            "total_economic_impact_usd"
        ]
    )

    assert np.allclose(
        expected,
        simulation_comparison[
            "economic_impact_reduction_usd"
        ],
        atol=0.05,
        rtol=0,
    )
