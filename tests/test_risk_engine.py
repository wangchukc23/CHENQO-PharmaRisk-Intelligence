
"""
Independent Pharmaceutical Risk Assessment Tests
"""

import numpy as np
import pytest


pytestmark = pytest.mark.risk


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


def classify_risk(score):

    if score < 25:
        return "Low"

    if score < 50:
        return "Moderate"

    if score < 75:
        return "High"

    return "Critical"


@pytest.mark.parametrize(
    "score,expected",
    [
        (0, "Low"),
        (24.99, "Low"),
        (25, "Moderate"),
        (49.99, "Moderate"),
        (50, "High"),
        (74.99, "High"),
        (75, "Critical"),
        (100, "Critical"),
    ],
)
def test_reference_risk_boundaries(
    score,
    expected,
):

    assert classify_risk(score) == expected


def test_supplier_weights():

    assert sum(
        SUPPLIER_WEIGHTS.values()
    ) == pytest.approx(1.0)


def test_product_weights():

    assert sum(
        PRODUCT_WEIGHTS.values()
    ) == pytest.approx(1.0)


def test_supplier_score_range(supplier_risk):

    assert supplier_risk[
        "supplier_risk_score"
    ].between(0, 100).all()


def test_product_score_range(product_risk):

    assert product_risk[
        "product_risk_score"
    ].between(0, 100).all()


def test_supplier_weighted_scores(
    supplier_risk,
):

    expected = sum(
        supplier_risk[column] * weight
        for column, weight
        in SUPPLIER_WEIGHTS.items()
    )

    assert np.allclose(
        expected,
        supplier_risk["supplier_risk_score"],
        atol=0.05,
        rtol=0,
    )


def test_product_weighted_scores(
    product_risk,
):

    expected = sum(
        product_risk[column] * weight
        for column, weight
        in PRODUCT_WEIGHTS.items()
    )

    assert np.allclose(
        expected,
        product_risk["product_risk_score"],
        atol=0.05,
        rtol=0,
    )


def test_supplier_contribution_identity(
    supplier_risk,
):

    columns = [
        f"{column}_contribution"
        for column in SUPPLIER_WEIGHTS
    ]

    expected = supplier_risk[
        columns
    ].sum(axis=1)

    assert np.allclose(
        expected,
        supplier_risk["supplier_risk_score"],
        atol=0.05,
        rtol=0,
    )


def test_product_contribution_identity(
    product_risk,
):

    columns = [
        f"{column}_contribution"
        for column in PRODUCT_WEIGHTS
    ]

    expected = product_risk[
        columns
    ].sum(axis=1)

    assert np.allclose(
        expected,
        product_risk["product_risk_score"],
        atol=0.05,
        rtol=0,
    )


def test_supplier_classification(
    supplier_risk,
):

    expected = supplier_risk[
        "supplier_risk_score"
    ].map(classify_risk)

    assert expected.eq(
        supplier_risk["supplier_risk_level"]
    ).all()


def test_product_classification(product_risk):

    expected = product_risk[
        "product_risk_score"
    ].map(classify_risk)

    assert expected.eq(
        product_risk["product_risk_level"]
    ).all()


def test_enterprise_vulnerability(product_risk):

    score = np.average(
        product_risk["product_risk_score"],
        weights=product_risk[
            "monthly_demand_value_usd"
        ],
    )

    assert round(score, 2) == 43.76


def test_high_risk_suppliers(supplier_risk):

    actual = supplier_risk[
        "supplier_risk_level"
    ].isin([
        "High",
        "Critical",
    ]).sum()

    assert actual == 9


def test_high_risk_products(product_risk):

    actual = product_risk[
        "product_risk_level"
    ].isin([
        "High",
        "Critical",
    ]).sum()

    assert actual == 19


def test_stockout_products(product_risk):

    assert (
        product_risk["closing_stock_units"] <= 0
    ).sum() == 17


def test_product_hhi(product_risk):

    assert product_risk[
        "supplier_hhi"
    ].between(
        1 / 3 - 0.0001,
        1,
    ).all()


def test_effective_supplier_count(product_risk):

    expected = (
        1 / product_risk["supplier_hhi"]
    )

    assert np.allclose(
        expected,
        product_risk["effective_supplier_count"],
        atol=0.01,
        rtol=0,
    )
