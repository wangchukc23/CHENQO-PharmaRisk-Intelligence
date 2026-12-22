
"""
CHENQO PharmaRisk Intelligence
Stage 03: Analytical Database Development

Database engine: DuckDB
Data classification: Synthetic
"""

from pathlib import Path
import json
import duckdb
import pandas as pd
import math


# ==========================================================
# 1. CONFIGURATION
# ==========================================================

ROOT = Path(__file__).resolve().parents[1]

RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
DB_DIR = ROOT / "database"

DB_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_DIR / "pharmarisk.duckdb"
TEMP_DB = DB_DIR / "pharmarisk_build.duckdb"

if TEMP_DB.exists():
    TEMP_DB.unlink()

TABLES = {
    "countries": ("country_code", 12),
    "suppliers": ("supplier_id", 120),
    "products": ("product_id", 60),
    "supply_contracts": ("contract_id", 180),
    "shipments": ("shipment_id", 15000),
    "inventory": ("inventory_id", 720),
}

for table in TABLES:
    if not (RAW / f"{table}.csv").exists():
        raise FileNotFoundError(
            f"Missing dataset: {table}.csv"
        )

con = duckdb.connect(str(TEMP_DB))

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


# ==========================================================
# 2. LOAD BUSINESS TABLES
# ==========================================================

try:

    for table, (pk, expected) in TABLES.items():

        source = RAW / f"{table}.csv"

        con.execute(
            f"""
            CREATE TABLE {table} AS
            SELECT *
            FROM read_csv_auto(
                ?,
                header = true,
                sample_size = -1
            )
            """,
            [str(source)],
        )

        con.execute(
            f"""
            ALTER TABLE {table}
            ADD PRIMARY KEY ({pk})
            """
        )

        actual = con.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        validate(
            f"{table}: record count",
            actual == expected,
        )

        print(
            f"Loaded {table:<22}"
            f"{actual:>10,} records"
        )


    # ======================================================
    # 3. RELATIONSHIP VALIDATION
    # ======================================================

    relationships = [
        (
            "suppliers", "country_code",
            "countries", "country_code"
        ),
        (
            "supply_contracts", "supplier_id",
            "suppliers", "supplier_id"
        ),
        (
            "supply_contracts", "product_id",
            "products", "product_id"
        ),
        (
            "shipments", "contract_id",
            "supply_contracts", "contract_id"
        ),
        (
            "shipments", "supplier_id",
            "suppliers", "supplier_id"
        ),
        (
            "shipments", "product_id",
            "products", "product_id"
        ),
        (
            "shipments", "origin_country",
            "countries", "country_code"
        ),
        (
            "shipments", "destination_country",
            "countries", "country_code"
        ),
        (
            "inventory", "product_id",
            "products", "product_id"
        ),
    ]

    for child, fk, parent, pk in relationships:

        unmatched = con.execute(
            f"""
            SELECT COUNT(*)
            FROM {child} c
            LEFT JOIN {parent} p
                ON c.{fk} = p.{pk}
            WHERE p.{pk} IS NULL
            """
        ).fetchone()[0]

        validate(
            f"{child}.{fk} references {parent}",
            unmatched == 0,
        )

    mismatch = con.execute(
        """
        SELECT COUNT(*)
        FROM shipments s
        JOIN supply_contracts c
            ON s.contract_id = c.contract_id
        WHERE s.supplier_id <> c.supplier_id
           OR s.product_id <> c.product_id
        """
    ).fetchone()[0]

    validate(
        "Shipment contract consistency",
        mismatch == 0,
    )


    # ======================================================
    # 4. ANALYTICAL VIEW DEFINITIONS
    # ======================================================

    views = {}


    # ------------------------------------------------------
    # VIEW 01: Executive performance indicators
    # ------------------------------------------------------

    views["vw_executive_kpis"] = """
    SELECT
        (SELECT COUNT(*) FROM suppliers)
            AS total_suppliers,

        (SELECT COUNT(*) FROM products)
            AS total_products,

        (SELECT COUNT(DISTINCT country_code)
         FROM suppliers)
            AS supplier_countries,

        COUNT(*) AS total_shipments,

        SUM(disruption_flag)
            AS disrupted_shipments,

        ROUND(
            AVG(disruption_flag) * 100, 2
        ) AS disruption_rate_pct,

        ROUND(
            AVG(
                CASE
                    WHEN delay_days = 0 THEN 1
                    ELSE 0
                END
            ) * 100, 2
        ) AS on_time_delivery_pct,

        ROUND(AVG(delay_days), 2)
            AS average_delay_days,

        ROUND(SUM(shipment_value_usd), 2)
            AS total_shipment_value_usd,

        ROUND(SUM(freight_cost_usd), 2)
            AS total_freight_cost_usd,

        SUM(ordered_units)
            AS total_ordered_units,

        SUM(received_units)
            AS total_received_units,

        ROUND(
            100.0 * SUM(received_units)
            / NULLIF(SUM(ordered_units), 0),
            2
        ) AS shipment_fill_rate_pct,

        (SELECT SUM(shortage_units)
         FROM inventory)
            AS total_shortage_units

    FROM shipments
    """


    # ------------------------------------------------------
    # VIEW 02: Monthly logistics performance
    # ------------------------------------------------------

    views["vw_monthly_shipments"] = """
    SELECT
        CAST(
            DATE_TRUNC('month', order_date)
            AS DATE
        ) AS month,

        COUNT(*) AS shipment_count,

        SUM(disruption_flag)
            AS disrupted_shipments,

        ROUND(
            AVG(disruption_flag) * 100, 2
        ) AS disruption_rate_pct,

        ROUND(AVG(delay_days), 2)
            AS average_delay_days,

        ROUND(SUM(shipment_value_usd), 2)
            AS shipment_value_usd,

        ROUND(SUM(freight_cost_usd), 2)
            AS freight_cost_usd,

        SUM(ordered_units) AS ordered_units,

        SUM(received_units) AS received_units

    FROM shipments

    GROUP BY 1
    """


    # ------------------------------------------------------
    # VIEW 03: Supplier performance intelligence
    # ------------------------------------------------------

    views["vw_supplier_performance"] = """
    WITH shipment_metrics AS (

        SELECT
            supplier_id,

            COUNT(*) AS shipment_count,

            SUM(disruption_flag)
                AS disrupted_shipments,

            ROUND(
                AVG(disruption_flag) * 100, 2
            ) AS disruption_rate_pct,

            ROUND(
                AVG(
                    CASE
                        WHEN delay_days = 0 THEN 1
                        ELSE 0
                    END
                ) * 100, 2
            ) AS observed_on_time_pct,

            ROUND(AVG(delay_days), 2)
                AS average_delay_days,

            ROUND(
                SUM(shipment_value_usd), 2
            ) AS shipment_value_usd,

            ROUND(
                100.0 * SUM(received_units)
                / NULLIF(SUM(ordered_units), 0),
                2
            ) AS fill_rate_pct

        FROM shipments
        GROUP BY supplier_id
    )

    SELECT
        s.*,
        c.country_name,
        c.region,
        c.country_risk_score,

        COALESCE(m.shipment_count, 0)
            AS shipment_count,

        COALESCE(m.disrupted_shipments, 0)
            AS disrupted_shipments,

        m.disruption_rate_pct,
        m.observed_on_time_pct,
        m.average_delay_days,

        COALESCE(m.shipment_value_usd, 0)
            AS shipment_value_usd,

        m.fill_rate_pct

    FROM suppliers s

    JOIN countries c
        ON s.country_code = c.country_code

    LEFT JOIN shipment_metrics m
        ON s.supplier_id = m.supplier_id
    """


    # ------------------------------------------------------
    # VIEW 04: Geographic exposure
    # ------------------------------------------------------

    views["vw_country_exposure"] = """
    WITH supplier_counts AS (

        SELECT
            country_code,
            COUNT(*) AS supplier_count
        FROM suppliers
        GROUP BY country_code

    ),

    shipment_metrics AS (

        SELECT
            origin_country AS country_code,

            COUNT(*) AS shipment_count,

            SUM(disruption_flag)
                AS disrupted_shipments,

            ROUND(
                AVG(disruption_flag) * 100, 2
            ) AS disruption_rate_pct,

            ROUND(AVG(delay_days), 2)
                AS average_delay_days,

            SUM(shipment_value_usd)
                AS shipment_value_usd

        FROM shipments
        GROUP BY origin_country

    )

    SELECT
        c.*,

        COALESCE(s.supplier_count, 0)
            AS supplier_count,

        COALESCE(m.shipment_count, 0)
            AS shipment_count,

        COALESCE(m.disrupted_shipments, 0)
            AS disrupted_shipments,

        m.disruption_rate_pct,
        m.average_delay_days,

        ROUND(
            COALESCE(m.shipment_value_usd, 0),
            2
        ) AS shipment_value_usd,

        ROUND(
            100.0
            * COALESCE(m.shipment_value_usd, 0)
            / NULLIF(
                SUM(
                    COALESCE(m.shipment_value_usd, 0)
                ) OVER (),
                0
            ),
            2
        ) AS procurement_exposure_pct

    FROM countries c

    LEFT JOIN supplier_counts s
        ON c.country_code = s.country_code

    LEFT JOIN shipment_metrics m
        ON c.country_code = m.country_code
    """


    # ------------------------------------------------------
    # VIEW 05: Product supplier concentration
    # ------------------------------------------------------

    views["vw_product_concentration"] = """
    WITH concentration AS (

        SELECT
            product_id,

            COUNT(DISTINCT supplier_id)
                AS supplier_count,

            MAX(allocation_share)
                AS largest_supplier_share,

            SUM(
                POWER(allocation_share, 2)
            ) AS supplier_hhi,

            SUM(
                allocation_share
                * contract_unit_cost_usd
            ) AS weighted_unit_cost_usd

        FROM supply_contracts
        GROUP BY product_id
    )

    SELECT
        p.*,
        c.supplier_count,

        ROUND(
            c.largest_supplier_share * 100, 2
        ) AS largest_supplier_share_pct,

        ROUND(c.supplier_hhi, 4)
            AS supplier_hhi,

        ROUND(
            1.0 / NULLIF(c.supplier_hhi, 0),
            2
        ) AS effective_supplier_count,

        ROUND(c.weighted_unit_cost_usd, 2)
            AS weighted_unit_cost_usd,

        CASE
            WHEN c.supplier_hhi >= 0.50
                THEN 'High'
            WHEN c.supplier_hhi >= 0.40
                THEN 'Moderate'
            ELSE 'Low'
        END AS concentration_level

    FROM products p

    JOIN concentration c
        ON p.product_id = c.product_id
    """


    # ------------------------------------------------------
    # VIEW 06: Latest inventory position
    # ------------------------------------------------------

    views["vw_latest_inventory"] = """
    WITH ranked AS (

        SELECT
            *,

            ROW_NUMBER() OVER (
                PARTITION BY product_id
                ORDER BY month DESC
            ) AS rn

        FROM inventory
    )

    SELECT
        i.* EXCLUDE (rn),

        p.product_name,
        p.therapeutic_category,
        p.criticality,
        p.safety_stock_days,

        CASE
            WHEN i.closing_stock_units = 0
                THEN 'Stockout'
            WHEN i.days_of_inventory
                 < p.safety_stock_days
                THEN 'Below Safety Stock'
            ELSE 'Adequate'
        END AS inventory_status

    FROM ranked i

    JOIN products p
        ON i.product_id = p.product_id

    WHERE i.rn = 1
    """


    # ------------------------------------------------------
    # VIEW 07: Monthly shortage intelligence
    # ------------------------------------------------------

    views["vw_monthly_shortages"] = """
    SELECT
        month,

        SUM(demand_units) AS demand_units,

        SUM(fulfilled_units) AS fulfilled_units,

        SUM(shortage_units) AS shortage_units,

        SUM(closing_stock_units)
            AS closing_stock_units,

        ROUND(
            SUM(inventory_value_usd), 2
        ) AS inventory_value_usd,

        ROUND(
            100.0 * SUM(fulfilled_units)
            / NULLIF(SUM(demand_units), 0),
            2
        ) AS demand_fill_rate_pct,

        COUNT(*) FILTER (
            WHERE shortage_units > 0
        ) AS products_with_shortages

    FROM inventory

    GROUP BY month
    """


    # ------------------------------------------------------
    # VIEW 08: Disruption reason analysis
    # ------------------------------------------------------

    views["vw_disruption_reasons"] = """
    SELECT
        disruption_reason,

        COUNT(*) AS disruption_count,

        ROUND(AVG(delay_days), 2)
            AS average_delay_days,

        SUM(ordered_units - received_units)
            AS unreceived_units,

        ROUND(
            SUM(shipment_value_usd), 2
        ) AS affected_shipment_value_usd

    FROM shipments

    WHERE disruption_flag = 1

    GROUP BY disruption_reason
    """


    # ------------------------------------------------------
    # VIEW 09: Predictive modelling dataset
    # Only pre-shipment predictors and outcome label
    # ------------------------------------------------------

    views["vw_prediction_dataset"] = """
    SELECT
        sh.shipment_id,
        sh.order_date,

        sh.supplier_id,
        sh.product_id,

        sh.transport_mode,
        sh.planned_lead_time_days,
        sh.ordered_units,

        s.years_in_operation,
        s.annual_capacity_units,
        s.on_time_delivery_rate,
        s.quality_acceptance_rate,
        s.financial_stability_score,
        s.compliance_score,

        c.geopolitical_risk,
        c.logistics_risk,
        c.regulatory_risk,
        c.country_risk_score,

        p.criticality,
        p.cold_chain_required,
        p.therapeutic_category,

        sh.disruption_flag

    FROM shipments sh

    JOIN suppliers s
        ON sh.supplier_id = s.supplier_id

    JOIN countries c
        ON s.country_code = c.country_code

    JOIN products p
        ON sh.product_id = p.product_id
    """


    # ------------------------------------------------------
    # VIEW 10: Historical financial exposure
    # ------------------------------------------------------

    views["vw_financial_exposure"] = """
    SELECT
        sh.product_id,

        p.product_name,
        p.therapeutic_category,
        p.criticality,

        COUNT(*) AS shipment_count,

        SUM(sh.disruption_flag)
            AS disrupted_shipments,

        ROUND(
            SUM(sh.shipment_value_usd), 2
        ) AS total_procurement_value_usd,

        ROUND(
            SUM(
                CASE
                    WHEN sh.disruption_flag = 1
                    THEN sh.shipment_value_usd
                    ELSE 0
                END
            ), 2
        ) AS disrupted_shipment_value_usd,

        SUM(
            sh.ordered_units - sh.received_units
        ) AS unreceived_units,

        ROUND(
            SUM(
                (sh.ordered_units - sh.received_units)
                * sc.contract_unit_cost_usd
            ), 2
        ) AS unreceived_goods_value_usd,

        ROUND(
            SUM(sh.freight_cost_usd), 2
        ) AS total_freight_cost_usd

    FROM shipments sh

    JOIN products p
        ON sh.product_id = p.product_id

    JOIN supply_contracts sc
        ON sh.contract_id = sc.contract_id

    GROUP BY
        sh.product_id,
        p.product_name,
        p.therapeutic_category,
        p.criticality
    """


    # ======================================================
    # 5. CREATE ANALYTICAL VIEWS
    # ======================================================

    for name, sql in views.items():

        con.execute(
            f"CREATE VIEW {name} AS {sql}"
        )

        rows = con.execute(
            f"SELECT COUNT(*) FROM {name}"
        ).fetchone()[0]

        validate(
            f"{name}: query execution",
            rows > 0,
        )

        print(
            f"Created {name:<32}"
            f"{rows:>8,} rows"
        )


    # ======================================================
    # 6. ANALYTICAL RECONCILIATION
    # ======================================================

    executive = con.execute(
        "SELECT * FROM vw_executive_kpis"
    ).fetchdf()

    validate(
        "Executive shipment count",
        executive.loc[0, "total_shipments"] == 15000,
    )

    validate(
        "Executive supplier count",
        executive.loc[0, "total_suppliers"] == 120,
    )

    validate(
        "Executive product count",
        executive.loc[0, "total_products"] == 60,
    )

    monthly_total = con.execute(
        """
        SELECT SUM(shipment_count)
        FROM vw_monthly_shipments
        """
    ).fetchone()[0]

    validate(
        "Monthly shipment reconciliation",
        monthly_total == 15000,
    )

    supplier_total = con.execute(
        """
        SELECT SUM(shipment_count)
        FROM vw_supplier_performance
        """
    ).fetchone()[0]

    validate(
        "Supplier shipment reconciliation",
        supplier_total == 15000,
    )

    country_total = con.execute(
        """
        SELECT SUM(shipment_count)
        FROM vw_country_exposure
        """
    ).fetchone()[0]

    validate(
        "Country shipment reconciliation",
        country_total == 15000,
    )

    shortage_total = con.execute(
        """
        SELECT SUM(shortage_units)
        FROM vw_monthly_shortages
        """
    ).fetchone()[0]

    validate(
        "Shortage reconciliation",
        shortage_total
        == executive.loc[0, "total_shortage_units"],
    )

    prediction_rows = con.execute(
        """
        SELECT COUNT(*)
        FROM vw_prediction_dataset
        """
    ).fetchone()[0]

    validate(
        "Prediction dataset reconciliation",
        prediction_rows == 15000,
    )

    inventory_rows = con.execute(
        """
        SELECT COUNT(*)
        FROM vw_latest_inventory
        """
    ).fetchone()[0]

    validate(
        "Latest inventory coverage",
        inventory_rows == 60,
    )

    financial_total = con.execute(
        """
        SELECT SUM(total_procurement_value_usd)
        FROM vw_financial_exposure
        """
    ).fetchone()[0]

    validate(
        "Financial exposure reconciliation",
        math.isclose(
            float(financial_total),
            float(
                executive.loc[
                    0, "total_shipment_value_usd"
                ]
            ),
            rel_tol=0,
            abs_tol=0.01,
        ),
    )

    invalid_hhi = con.execute(
        """
        SELECT COUNT(*)
        FROM vw_product_concentration
        WHERE supplier_hhi < 0.3333
           OR supplier_hhi > 1
        """
    ).fetchone()[0]

    validate(
        "Supplier concentration bounds",
        invalid_hhi == 0,
    )


    # ======================================================
    # 7. EXPORT SQL AND VALIDATION EVIDENCE
    # ======================================================

    sql_path = DB_DIR / "analytical_views.sql"

    with open(
        sql_path, "w", encoding="utf-8"
    ) as file:

        file.write(
            "-- CHENQO PharmaRisk Intelligence\n"
            "-- Analytical SQL Views\n\n"
        )

        for name, sql in views.items():

            file.write(
                f"CREATE OR REPLACE VIEW "
                f"{name} AS\n{sql.strip()};\n\n"
            )

    validation_df = pd.DataFrame(checks)

    validation_df.to_csv(
        PROCESSED / "database_validation.csv",
        index=False,
    )

    executive.to_csv(
        PROCESSED / "executive_kpis.csv",
        index=False,
    )

    catalog = []

    for table in TABLES:

        count = con.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        catalog.append({
            "object_name": table,
            "object_type": "TABLE",
            "record_count": count,
        })

    for view in views:

        count = con.execute(
            f"SELECT COUNT(*) FROM {view}"
        ).fetchone()[0]

        catalog.append({
            "object_name": view,
            "object_type": "VIEW",
            "record_count": count,
        })

    pd.DataFrame(catalog).to_csv(
        PROCESSED / "database_catalog.csv",
        index=False,
    )

    summary = {
        "project": "CHENQO PharmaRisk Intelligence",
        "database_engine": "DuckDB",
        "data_classification": "Synthetic",
        "database_file": DB_PATH.name,
        "business_tables": len(TABLES),
        "analytical_views": len(views),
        "business_records": sum(
            item["record_count"]
            for item in catalog
            if item["object_type"] == "TABLE"
        ),
        "relationships_validated": len(relationships),
        "validation_controls": len(checks),
        "validation_passed": int(
            (validation_df["status"] == "PASS").sum()
        ),
        "final_status": "PASS",
    }

    con.execute("CHECKPOINT")

finally:

    con.close()


# ==========================================================
# 8. PROMOTE VALIDATED DATABASE
# ==========================================================

TEMP_DB.replace(DB_PATH)

summary["database_size_mb"] = round(
    DB_PATH.stat().st_size / (1024 ** 2),
    2,
)

with open(
    PROCESSED / "database_summary.json",
    "w",
    encoding="utf-8",
) as file:

    json.dump(summary, file, indent=4)


# ==========================================================
# 9. COMPLETION REPORT
# ==========================================================

print()
print("=" * 65)
print("CHENQO PHARMARISK INTELLIGENCE")
print("STAGE 03: ANALYTICAL DATABASE DEVELOPMENT")
print("=" * 65)

print(f"Database engine: DuckDB")
print(f"Business tables: {summary['business_tables']}")
print(f"Analytical views: {summary['analytical_views']}")
print(f"Business records: {summary['business_records']:,}")
print(
    f"Relationships validated: "
    f"{summary['relationships_validated']}"
)
print(
    f"Validation controls: "
    f"{summary['validation_controls']}"
)
print(
    f"Validation passed: "
    f"{summary['validation_passed']}"
)
print(
    f"Database size: "
    f"{summary['database_size_mb']} MB"
)
print(f"Database location: {DB_PATH}")
print("Final status: PASS")
print("=" * 65)
