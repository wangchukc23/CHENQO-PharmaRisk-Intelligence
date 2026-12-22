
"""
CHENQO PharmaRisk Intelligence
Stage 02: Synthetic Pharmaceutical Supply Chain Data

Purpose:
    Generate reproducible pharmaceutical supply chain data
    for risk assessment, simulation and predictive analytics.

Data classification: Synthetic
"""

from pathlib import Path
import json

import numpy as np
import pandas as pd


# ==========================================================
# 1. PROJECT CONFIGURATION
# ==========================================================

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

RAW.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

SEED = 42
rng = np.random.default_rng(SEED)

N_SUPPLIERS = 120
N_PRODUCTS = 60
N_SHIPMENTS = 15000

START_DATE = pd.Timestamp("2024-01-01")
END_DATE = pd.Timestamp("2025-12-31")


# ==========================================================
# 2. COUNTRY RISK PROFILES
# ==========================================================

country_records = [
    ("USA", "United States", "North America", 18, 15, 20),
    ("CAN", "Canada", "North America", 12, 14, 15),
    ("MEX", "Mexico", "North America", 48, 42, 40),
    ("IND", "India", "Asia", 45, 38, 35),
    ("CHN", "China", "Asia", 65, 48, 42),
    ("DEU", "Germany", "Europe", 15, 12, 18),
    ("CHE", "Switzerland", "Europe", 10, 10, 12),
    ("IRL", "Ireland", "Europe", 12, 15, 14),
    ("JPN", "Japan", "Asia", 18, 20, 15),
    ("SGP", "Singapore", "Asia", 15, 12, 10),
    ("KOR", "South Korea", "Asia", 28, 20, 18),
    ("BRA", "Brazil", "South America", 42, 45, 38),
]

countries = pd.DataFrame(
    country_records,
    columns=[
        "country_code",
        "country_name",
        "region",
        "geopolitical_risk",
        "logistics_risk",
        "regulatory_risk",
    ],
)

countries["country_risk_score"] = (
    0.40 * countries["geopolitical_risk"]
    + 0.35 * countries["logistics_risk"]
    + 0.25 * countries["regulatory_risk"]
).round(2)


# ==========================================================
# 3. SUPPLIER MASTER DATA
# ==========================================================

supplier_types = [
    "API Manufacturer",
    "Finished Drug Manufacturer",
    "Contract Manufacturer",
    "Specialty Pharmaceutical Supplier",
]

supplier_records = []

for i in range(N_SUPPLIERS):

    country = countries.iloc[
        rng.choice(
            len(countries),
            p=[
                0.15, 0.04, 0.04, 0.23,
                0.20, 0.07, 0.05, 0.05,
                0.05, 0.03, 0.05, 0.04,
            ],
        )
    ]

    supplier_records.append({
        "supplier_id": f"SUP-{i + 1:04d}",
        "supplier_name": f"Pharma Supplier {i + 1:03d}",
        "country_code": country["country_code"],
        "supplier_type": rng.choice(supplier_types),
        "years_in_operation": int(rng.integers(3, 41)),
        "annual_capacity_units": int(
            rng.integers(100000, 5000000)
        ),
        "on_time_delivery_rate": round(
            rng.uniform(0.72, 0.995), 4
        ),
        "quality_acceptance_rate": round(
            rng.uniform(0.90, 0.999), 4
        ),
        "financial_stability_score": round(
            rng.uniform(40, 100), 2
        ),
        "compliance_score": round(
            rng.uniform(55, 100), 2
        ),
        "average_lead_time_days": int(
            rng.integers(7, 61)
        ),
        "cold_chain_capable": int(
            rng.random() < 0.65
        ),
    })

suppliers = pd.DataFrame(supplier_records)


# ==========================================================
# 4. PHARMACEUTICAL PRODUCT MASTER
# ==========================================================

drug_categories = [
    "Antibiotics",
    "Cardiovascular",
    "Oncology",
    "Diabetes",
    "Respiratory",
    "Neurology",
    "Vaccines",
    "Anesthetics",
    "Emergency Medicine",
    "Immunology",
]

product_records = []

for i in range(N_PRODUCTS):

    category = str(rng.choice(drug_categories))

    cold_chain = int(
        category == "Vaccines"
        or rng.random() < 0.20
    )

    cost = round(rng.uniform(2, 150), 2)

    product_records.append({
        "product_id": f"PRD-{i + 1:04d}",
        "product_name": f"{category} Product {i + 1:03d}",
        "therapeutic_category": category,
        "criticality": rng.choice(
            ["Standard", "Essential", "Critical"],
            p=[0.30, 0.40, 0.30],
        ),
        "cold_chain_required": cold_chain,
        "shelf_life_months": int(
            rng.integers(12, 49)
        ),
        "unit_cost_usd": cost,
        "unit_selling_price_usd": round(
            cost * rng.uniform(1.25, 2.50), 2
        ),
        "monthly_demand_units": int(
            rng.integers(1000, 25001)
        ),
        "safety_stock_days": int(
            rng.integers(15, 46)
        ),
    })

products = pd.DataFrame(product_records)


# ==========================================================
# 5. SUPPLY CONTRACTS
# ==========================================================

contract_records = []
contract_number = 1

for product in products.itertuples(index=False):

    eligible = suppliers.copy()

    if product.cold_chain_required:
        eligible = eligible[
            eligible["cold_chain_capable"] == 1
        ]

    selected = rng.choice(
        eligible["supplier_id"].to_numpy(),
        size=3,
        replace=False,
    )

    allocation = rng.dirichlet([5, 2, 1])

    for j, supplier_id in enumerate(selected):

        contract_records.append({
            "contract_id": f"CTR-{contract_number:05d}",
            "product_id": product.product_id,
            "supplier_id": supplier_id,
            "allocation_share": float(allocation[j]),
            "contract_unit_cost_usd": round(
                product.unit_cost_usd
                * rng.uniform(0.85, 1.15), 2
            ),
            "contract_start_date": "2024-01-01",
            "contract_end_date": "2027-12-31",
            "contract_status": "Active",
        })

        contract_number += 1

contracts = pd.DataFrame(contract_records)


# ==========================================================
# 6. HISTORICAL SHIPMENT DATA
# ==========================================================

shipment_modes = [
    "Ocean Freight",
    "Air Freight",
    "Road Freight",
    "Rail Freight",
]

supplier_lookup = suppliers.set_index("supplier_id")
product_lookup = products.set_index("product_id")
country_lookup = countries.set_index("country_code")

shipment_records = []

for i in range(N_SHIPMENTS):

    contract = contracts.iloc[
        rng.integers(0, len(contracts))
    ]

    supplier = supplier_lookup.loc[
        contract["supplier_id"]
    ]

    product = product_lookup.loc[
        contract["product_id"]
    ]

    country = country_lookup.loc[
        supplier["country_code"]
    ]

    order_date = START_DATE + pd.Timedelta(
        days=int(
            rng.integers(
                0, (END_DATE - START_DATE).days + 1
            )
        )
    )

    planned_days = int(
        supplier["average_lead_time_days"]
    )

    # Simulated disruption probability.
    # Uses only information available before shipment.

    probability = (
        0.03
        + 0.30 * (1 - supplier["on_time_delivery_rate"])
        + 0.20 * (country["country_risk_score"] / 100)
        + 0.15 * (1 - supplier["compliance_score"] / 100)
        + 0.04 * product["cold_chain_required"]
    )

    probability = float(
        np.clip(probability, 0.02, 0.75)
    )

    disrupted = int(rng.random() < probability)

    if disrupted:
        delay = int(rng.integers(3, 31))
        reason = str(rng.choice([
            "Transport Disruption",
            "Customs Delay",
            "Production Interruption",
            "Quality Inspection",
            "Geopolitical Event",
        ]))
    else:
        delay = int(rng.integers(-2, 3))
        reason = "None"

    actual_days = max(1, planned_days + delay)

    quantity = int(rng.integers(200, 5001))

    if disrupted:
        received = int(
            quantity * rng.uniform(0.75, 1.0)
        )
    else:
        received = quantity

    shipment_records.append({
        "shipment_id": f"SHP-{i + 1:06d}",
        "contract_id": contract["contract_id"],
        "supplier_id": contract["supplier_id"],
        "product_id": contract["product_id"],
        "origin_country": supplier["country_code"],
        "destination_country": "USA",
        "order_date": order_date,
        "expected_delivery_date": (
            order_date
            + pd.Timedelta(days=planned_days)
        ),
        "actual_delivery_date": (
            order_date
            + pd.Timedelta(days=actual_days)
        ),
        "transport_mode": rng.choice(shipment_modes),
        "planned_lead_time_days": planned_days,
        "actual_lead_time_days": actual_days,
        "delay_days": max(0, actual_days - planned_days),
        "ordered_units": quantity,
        "received_units": received,
        "shipment_value_usd": round(
            quantity * contract["contract_unit_cost_usd"],
            2
        ),
        "freight_cost_usd": round(
            quantity * rng.uniform(0.20, 2.50), 2
        ),
        "disruption_flag": disrupted,
        "disruption_reason": reason,
    })

shipments = pd.DataFrame(shipment_records)

shipments = shipments.sort_values(
    ["order_date", "shipment_id"]
).reset_index(drop=True)


# ==========================================================
# 7. MONTHLY INVENTORY DATA
# ==========================================================

inventory_records = []

months = pd.date_range(
    "2025-01-01",
    periods=12,
    freq="MS",
)

for product in products.itertuples(index=False):

    opening_stock = int(
        product.monthly_demand_units * 1.2
    )

    for month in months:

        demand = int(
            product.monthly_demand_units
            * rng.uniform(0.75, 1.35)
        )

        replenishment = int(
            product.monthly_demand_units
            * rng.uniform(0.60, 1.30)
        )

        available = opening_stock + replenishment
        fulfilled = min(available, demand)
        shortage = max(0, demand - fulfilled)
        closing_stock = available - fulfilled

        inventory_records.append({
            "inventory_id": (
                f"INV-{product.product_id}-"
                f"{month.strftime('%Y%m')}"
            ),
            "product_id": product.product_id,
            "month": month,
            "opening_stock_units": opening_stock,
            "replenishment_units": replenishment,
            "demand_units": demand,
            "fulfilled_units": fulfilled,
            "shortage_units": shortage,
            "closing_stock_units": closing_stock,
            "days_of_inventory": round(
                closing_stock / max(demand / 30, 1),
                2
            ),
            "inventory_value_usd": round(
                closing_stock * product.unit_cost_usd,
                2
            ),
        })

        opening_stock = closing_stock

inventory = pd.DataFrame(inventory_records)


# ==========================================================
# 8. DATA VALIDATION
# ==========================================================

datasets = {
    "countries": countries,
    "suppliers": suppliers,
    "products": products,
    "supply_contracts": contracts,
    "shipments": shipments,
    "inventory": inventory,
}

primary_keys = {
    "countries": "country_code",
    "suppliers": "supplier_id",
    "products": "product_id",
    "supply_contracts": "contract_id",
    "shipments": "shipment_id",
    "inventory": "inventory_id",
}

expected_counts = {
    "countries": 12,
    "suppliers": 120,
    "products": 60,
    "supply_contracts": 180,
    "shipments": 15000,
    "inventory": 720,
}

checks = []


def validate(name, condition):

    passed = bool(condition)

    checks.append({
        "control": name,
        "status": "PASS" if passed else "FAIL",
    })

    if not passed:
        raise ValueError(
            f"Validation failed: {name}"
        )


for name, df in datasets.items():

    validate(
        f"{name}: record count",
        len(df) == expected_counts[name],
    )

    validate(
        f"{name}: primary key uniqueness",
        df[primary_keys[name]].is_unique,
    )

    validate(
        f"{name}: no missing values",
        df.isna().sum().sum() == 0,
    )

validate(
    "Supplier country references",
    suppliers["country_code"].isin(
        countries["country_code"]
    ).all(),
)

validate(
    "Contract supplier references",
    contracts["supplier_id"].isin(
        suppliers["supplier_id"]
    ).all(),
)

validate(
    "Contract product references",
    contracts["product_id"].isin(
        products["product_id"]
    ).all(),
)

validate(
    "Shipment contract references",
    shipments["contract_id"].isin(
        contracts["contract_id"]
    ).all(),
)

validate(
    "Inventory product references",
    inventory["product_id"].isin(
        products["product_id"]
    ).all(),
)

validate(
    "Contract allocation reconciliation",
    np.allclose(
        contracts.groupby("product_id")[
            "allocation_share"
        ].sum(),
        1.0,
    ),
)

validate(
    "Three suppliers per product",
    (
        contracts.groupby("product_id")[
            "supplier_id"
        ].nunique() == 3
    ).all(),
)

validate(
    "Shipment quantity reconciliation",
    (
        shipments["received_units"]
        <= shipments["ordered_units"]
    ).all(),
)

validate(
    "Inventory balance reconciliation",
    (
        inventory["opening_stock_units"]
        + inventory["replenishment_units"]
        - inventory["fulfilled_units"]
        == inventory["closing_stock_units"]
    ).all(),
)

validate(
    "Inventory demand reconciliation",
    (
        inventory["fulfilled_units"]
        + inventory["shortage_units"]
        == inventory["demand_units"]
    ).all(),
)

validate(
    "Nonnegative inventory",
    (inventory["closing_stock_units"] >= 0).all(),
)

validate(
    "Valid shipment disruption labels",
    set(shipments["disruption_flag"].unique())
    == {0, 1},
)


# ==========================================================
# 9. EXPORT DATASETS
# ==========================================================

for name, df in datasets.items():

    df.to_csv(
        RAW / f"{name}.csv",
        index=False,
    )

validation_report = pd.DataFrame(checks)

validation_report.to_csv(
    PROCESSED / "data_validation_report.csv",
    index=False,
)

summary = {
    "project": "CHENQO PharmaRisk Intelligence",
    "data_classification": "Synthetic",
    "random_seed": SEED,
    "dataset_count": len(datasets),
    "total_records": sum(
        len(df) for df in datasets.values()
    ),
    "total_columns": sum(
        len(df.columns) for df in datasets.values()
    ),
    "validation_controls": len(checks),
    "validation_passed": int(
        (validation_report["status"] == "PASS").sum()
    ),
    "disrupted_shipments": int(
        shipments["disruption_flag"].sum()
    ),
    "disruption_rate_pct": round(
        shipments["disruption_flag"].mean() * 100,
        2,
    ),
    "total_shipment_value_usd": round(
        shipments["shipment_value_usd"].sum(), 2
    ),
    "total_shortage_units": int(
        inventory["shortage_units"].sum()
    ),
    "datasets": {
        name: {
            "records": len(df),
            "columns": len(df.columns),
        }
        for name, df in datasets.items()
    },
}

with open(
    PROCESSED / "dataset_summary.json",
    "w",
    encoding="utf-8",
) as file:

    json.dump(summary, file, indent=4)


# ==========================================================
# 10. COMPLETION REPORT
# ==========================================================

print("=" * 65)
print("CHENQO PHARMARISK INTELLIGENCE")
print("STAGE 02: DATA GENERATION AND VALIDATION")
print("=" * 65)

for name, df in datasets.items():

    print(
        f"{name:<22}"
        f"{len(df):>10,} records"
        f"{len(df.columns):>5} columns"
    )

print("-" * 65)
print(f"Total records: {summary['total_records']:,}")
print(f"Total columns: {summary['total_columns']}")
print(f"Validation controls: {len(checks)}")
print(f"Validation passed: {summary['validation_passed']}")
print(f"Disrupted shipments: {summary['disrupted_shipments']:,}")
print(f"Disruption rate: {summary['disruption_rate_pct']}%")
print(f"Shortage units: {summary['total_shortage_units']:,}")
print("Data classification: SYNTHETIC")
print("Final status: PASS")
print("=" * 65)
