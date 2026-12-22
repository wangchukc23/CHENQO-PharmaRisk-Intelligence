
"""
CHENQO PharmaRisk Intelligence
Shared Testing Fixtures
"""

from pathlib import Path

import duckdb
import pandas as pd
import pytest


ROOT = Path(__file__).resolve().parents[1]

RAW = ROOT / "data" / "raw"

PROCESSED = ROOT / "data" / "processed"

DATABASE = ROOT / "database" / "pharmarisk.duckdb"


@pytest.fixture(scope="session")
def project_root():

    return ROOT


@pytest.fixture(scope="session")
def raw_data():

    names = [
        "countries",
        "suppliers",
        "products",
        "supply_contracts",
        "shipments",
        "inventory",
    ]

    return {
        name: pd.read_csv(RAW / f"{name}.csv")
        for name in names
    }


@pytest.fixture(scope="session")
def db():

    connection = duckdb.connect(
        str(DATABASE),
        read_only=True,
    )

    yield connection

    connection.close()


@pytest.fixture(scope="session")
def supplier_risk():

    return pd.read_csv(
        PROCESSED / "supplier_risk_assessment.csv"
    )


@pytest.fixture(scope="session")
def product_risk():

    return pd.read_csv(
        PROCESSED / "product_risk_assessment.csv"
    )


@pytest.fixture(scope="session")
def simulation_comparison():

    return pd.read_csv(
        PROCESSED / "simulation_strategy_comparison.csv"
    )


@pytest.fixture(scope="session")
def simulation_details():

    return pd.read_csv(
        PROCESSED / "simulation_product_details.csv"
    )


@pytest.fixture(scope="session")
def predictions():

    return pd.read_csv(
        PROCESSED / "ml_shipment_predictions.csv"
    )


@pytest.fixture(scope="session")
def model_performance():

    return pd.read_csv(
        PROCESSED / "ml_model_performance.csv"
    )


@pytest.fixture(scope="session")
def simulation_inputs(db):

    products = db.execute(
        """
        SELECT
            p.*,
            i.closing_stock_units,
            i.days_of_inventory
        FROM products AS p
        JOIN vw_latest_inventory AS i
            ON p.product_id = i.product_id
        """
    ).fetchdf()

    contracts = db.execute(
        "SELECT * FROM supply_contracts"
    ).fetchdf()

    suppliers = db.execute(
        "SELECT * FROM suppliers"
    ).fetchdf()

    return products, contracts, suppliers
