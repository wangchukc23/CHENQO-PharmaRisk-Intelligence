
"""
Independent Data and Database Integrity Tests
"""

import numpy as np
import pytest


pytestmark = pytest.mark.data


EXPECTED_COUNTS = {
    "countries": 12,
    "suppliers": 120,
    "products": 60,
    "supply_contracts": 180,
    "shipments": 15000,
    "inventory": 720,
}


PRIMARY_KEYS = {
    "countries": "country_code",
    "suppliers": "supplier_id",
    "products": "product_id",
    "supply_contracts": "contract_id",
    "shipments": "shipment_id",
    "inventory": "inventory_id",
}


@pytest.mark.parametrize(
    "table,expected",
    EXPECTED_COUNTS.items(),
)
def test_raw_record_counts(
    raw_data,
    table,
    expected,
):

    assert len(raw_data[table]) == expected


@pytest.mark.parametrize(
    "table,key",
    PRIMARY_KEYS.items(),
)
def test_primary_key_integrity(
    raw_data,
    table,
    key,
):

    assert raw_data[table][key].notna().all()

    assert raw_data[table][key].is_unique


@pytest.mark.parametrize(
    "table,expected",
    EXPECTED_COUNTS.items(),
)
def test_database_record_counts(
    db,
    table,
    expected,
):

    actual = db.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    assert actual == expected


def test_total_business_records(raw_data):

    assert sum(
        len(data)
        for data in raw_data.values()
    ) == 16092


@pytest.mark.parametrize(
    "child,foreign_key,parent,parent_key",
    [
        (
            "suppliers",
            "country_code",
            "countries",
            "country_code",
        ),
        (
            "supply_contracts",
            "supplier_id",
            "suppliers",
            "supplier_id",
        ),
        (
            "supply_contracts",
            "product_id",
            "products",
            "product_id",
        ),
        (
            "shipments",
            "contract_id",
            "supply_contracts",
            "contract_id",
        ),
        (
            "shipments",
            "supplier_id",
            "suppliers",
            "supplier_id",
        ),
        (
            "shipments",
            "product_id",
            "products",
            "product_id",
        ),
        (
            "shipments",
            "origin_country",
            "countries",
            "country_code",
        ),
        (
            "shipments",
            "destination_country",
            "countries",
            "country_code",
        ),
        (
            "inventory",
            "product_id",
            "products",
            "product_id",
        ),
    ],
)
def test_foreign_key_integrity(
    raw_data,
    child,
    foreign_key,
    parent,
    parent_key,
):

    assert raw_data[child][foreign_key].isin(
        raw_data[parent][parent_key]
    ).all()


def test_contract_allocation(raw_data):

    contracts = raw_data["supply_contracts"]

    allocations = contracts.groupby(
        "product_id"
    )["allocation_share"].sum()

    assert np.allclose(
        allocations,
        1.0,
        atol=1e-5,
        rtol=0,
    )


def test_supplier_diversification(raw_data):

    counts = raw_data[
        "supply_contracts"
    ].groupby(
        "product_id"
    )["supplier_id"].nunique()

    assert counts.eq(3).all()


def test_shipment_quantity_integrity(raw_data):

    data = raw_data["shipments"]

    assert data["ordered_units"].ge(0).all()

    assert data["received_units"].ge(0).all()

    assert (
        data["received_units"]
        <= data["ordered_units"]
    ).all()


def test_inventory_balance(raw_data):

    data = raw_data["inventory"]

    calculated = (
        data["opening_stock_units"]
        + data["replenishment_units"]
        - data["fulfilled_units"]
    )

    assert np.allclose(
        calculated,
        data["closing_stock_units"],
    )


def test_inventory_shortage_identity(raw_data):

    data = raw_data["inventory"]

    assert np.allclose(
        data["demand_units"]
        - data["fulfilled_units"],
        data["shortage_units"],
    )


def test_inventory_product_month_uniqueness(
    raw_data,
):

    assert not raw_data[
        "inventory"
    ].duplicated([
        "product_id",
        "month",
    ]).any()


def test_disruption_count(raw_data):

    assert raw_data[
        "shipments"
    ]["disruption_flag"].sum() == 2706


def test_procurement_value(raw_data):

    actual = raw_data[
        "shipments"
    ]["shipment_value_usd"].sum()

    assert actual == pytest.approx(
        2935661008.77,
        abs=0.05,
        rel=0,
    )


def test_database_procurement_reconciliation(
    db,
    raw_data,
):

    actual = db.execute(
        """
        SELECT total_shipment_value_usd
        FROM vw_executive_kpis
        """
    ).fetchone()[0]

    expected = raw_data[
        "shipments"
    ]["shipment_value_usd"].sum()

    assert actual == pytest.approx(
        expected,
        abs=0.05,
        rel=0,
    )
