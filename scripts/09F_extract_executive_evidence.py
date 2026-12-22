
"""
CHENQO PharmaRisk Intelligence
Stage 09F.2: Executive Evidence Extraction and Reconciliation

Author: Cheki Wangchuk
Version: 1.0.0

Purpose:
    Consolidate and reconcile analytical evidence for
    executive business intelligence reporting.

Data classification:
    Synthetic demonstration data.

Source databases and analytical files are read-only.
"""

from pathlib import Path
from datetime import datetime
import hashlib
import json
import shutil

import duckdb
import numpy as np
import pandas as pd


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT / "data" / "processed"

DATABASE = ROOT / "database" / "pharmarisk.duckdb"

REPORT_DIR = ROOT / "reports" / "executive"

TABLE_DIR = REPORT_DIR / "tables"

EVIDENCE_DIR = REPORT_DIR / "evidence"

VALIDATION_DIR = ROOT / "reports" / "validation"

RUN_ID = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

ARCHIVE = VALIDATION_DIR / f"Stage09F2_{RUN_ID}"

REQUIRED_FILES = [
    "executive_kpis.csv",
    "dataset_summary.json",
    "database_summary.json",
    "supplier_risk_assessment.csv",
    "product_risk_assessment.csv",
    "country_risk_assessment.csv",
    "risk_dimension_analysis.csv",
    "risk_distribution.csv",
    "risk_assessment_summary.json",
    "simulation_scenario_summary.csv",
    "simulation_product_details.csv",
    "simulation_strategy_comparison.csv",
    "simulation_recommendations.csv",
    "simulation_summary.json",
    "ml_model_performance.csv",
    "ml_feature_importance.csv",
    "ml_review_capacity.csv",
    "ml_risk_distribution.csv",
    "ml_data_partitions.csv",
    "ml_model_summary.json",
]

RISK_ORDER = [
    "Low",
    "Moderate",
    "High",
    "Critical",
]

CHECKS = []
TABLES = {}
SOURCES = {}
FINDINGS = {}


# ============================================================
# 2. SUPPORTING FUNCTIONS
# ============================================================

def section(title):

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def check(control, condition, details=""):

    passed = bool(condition)

    status = "PASS" if passed else "FAIL"

    CHECKS.append({
        "control": control,
        "status": status,
        "details": str(details),
    })

    print(f"[{status}] {control}")

    if details:
        print(f"       {details}")

    return passed


def close(actual, expected, tolerance=0.01):

    return np.isclose(
        float(actual),
        float(expected),
        atol=tolerance,
        rtol=0,
    )


def hash_file(path):

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()


def read_csv(filename):

    return pd.read_csv(DATA_DIR / filename)


def read_json(filename):

    with (DATA_DIR / filename).open(
        encoding="utf-8-sig"
    ) as file:

        return json.load(file)


def json_default(value):

    if isinstance(value, np.generic):
        return value.item()

    if isinstance(value, Path):
        return str(value)

    if isinstance(value, pd.Timestamp):
        return value.isoformat()

    raise TypeError(
        f"Unsupported JSON type: {type(value)}"
    )


def write_json(path, data):

    with path.open("w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            default=json_default,
            allow_nan=False,
        )


def register_table(filename, dataframe):

    TABLES[filename] = dataframe.copy()

    print(
        f"Prepared: {filename} "
        f"({len(dataframe):,} rows)"
    )


def require_columns(dataframe, columns, source):

    missing = [
        column
        for column in columns
        if column not in dataframe.columns
    ]

    if not check(
        f"{source}: required columns",
        not missing,
        missing if missing else "All available",
    ):
        raise ValueError(
            f"Missing columns in {source}: {missing}"
        )


# ============================================================
# 3. SOURCE INVENTORY
# ============================================================

def validate_sources():

    section("PHASE 1: SOURCE INVENTORY")

    for filename in REQUIRED_FILES:

        path = DATA_DIR / filename

        exists = path.is_file()

        check(
            f"{filename}: available",
            exists,
        )

        if not exists:
            continue

        size = path.stat().st_size

        check(
            f"{filename}: non-empty",
            size > 0,
            f"{size:,} bytes",
        )

        if size == 0:
            continue

        SOURCES[str(path.relative_to(ROOT))] = {
            "filename": filename,
            "size_bytes": size,
            "sha256": hash_file(path),
        }

    if check(
        "Analytical database available",
        DATABASE.is_file(),
    ):

        SOURCES[str(DATABASE.relative_to(ROOT))] = {
            "filename": DATABASE.name,
            "size_bytes": DATABASE.stat().st_size,
            "sha256": hash_file(DATABASE),
        }

    if any(
        item["status"] == "FAIL"
        for item in CHECKS
    ):
        raise RuntimeError(
            "Source readiness validation failed."
        )

    # Confirm every declared source can be parsed.

    for filename in REQUIRED_FILES:

        if filename.endswith(".csv"):

            frame = read_csv(filename)

            check(
                f"{filename}: readable",
                not frame.empty,
                f"{len(frame):,} records",
            )

        else:

            content = read_json(filename)

            check(
                f"{filename}: readable JSON",
                isinstance(content, dict)
                and bool(content),
            )


# ============================================================
# 4. ENTERPRISE PERFORMANCE
# ============================================================

def extract_enterprise(connection):

    section("PHASE 2: ENTERPRISE PERFORMANCE")

    kpis = connection.execute(
        "SELECT * FROM vw_executive_kpis"
    ).df()

    check(
        "Executive KPI record count",
        len(kpis) == 1,
    )

    exported = read_csv("executive_kpis.csv")

    for column in kpis.columns:

        if column not in exported.columns:

            check(
                f"KPI export column: {column}",
                False,
            )

            continue

        check(
            f"KPI reconciliation: {column}",
            close(
                kpis.iloc[0][column],
                exported.iloc[0][column],
            ),
        )

    counts = connection.execute("""
        SELECT
            (SELECT COUNT(*) FROM suppliers)
                AS total_suppliers,

            (SELECT COUNT(*) FROM products)
                AS total_products,

            (SELECT COUNT(*) FROM shipments)
                AS total_shipments,

            (SELECT COUNT(DISTINCT country_code)
             FROM suppliers)
                AS supplier_countries,

            (SELECT SUM(CAST(disruption_flag AS INTEGER))
             FROM shipments)
                AS disrupted_shipments,

            (SELECT SUM(shortage_units)
             FROM inventory)
                AS total_shortage_units,

            (SELECT SUM(shipment_value_usd)
             FROM shipments)
                AS total_shipment_value_usd
    """).df()

    for column in counts.columns:

        check(
            f"Independent database KPI: {column}",
            close(
                counts.iloc[0][column],
                kpis.iloc[0][column],
            ),
        )

    register_table(
        "01_enterprise_performance.csv",
        kpis,
    )

    FINDINGS["enterprise"] = (
        kpis.iloc[0].to_dict()
    )

    monthly = connection.execute("""
        SELECT *
        FROM vw_monthly_shipments
        ORDER BY month
    """).df()

    check(
        "Monthly shipment count reconciliation",
        close(
            monthly["shipment_count"].sum(),
            kpis.iloc[0]["total_shipments"],
        ),
    )

    check(
        "Monthly disruption reconciliation",
        close(
            monthly["disrupted_shipments"].sum(),
            kpis.iloc[0]["disrupted_shipments"],
        ),
    )

    register_table(
        "02_monthly_performance.csv",
        monthly,
    )


# ============================================================
# 5. GEOGRAPHIC EXPOSURE
# ============================================================

def extract_geographic(connection):

    section("PHASE 3: GEOGRAPHIC EXPOSURE")

    countries = read_csv(
        "country_risk_assessment.csv"
    )

    require_columns(
        countries,
        [
            "country_code",
            "country_name",
            "supplier_count",
            "shipment_value_usd",
            "procurement_share_pct",
            "average_supplier_risk",
        ],
        "Country risk assessment",
    )

    exposure = connection.execute("""
        SELECT *
        FROM vw_country_exposure
        ORDER BY procurement_exposure_pct DESC
    """).df()

    check(
        "Country identifiers unique",
        countries["country_code"].is_unique,
    )

    check(
        "Country exposure totals 100 percent",
        close(
            countries["procurement_share_pct"].sum(),
            100,
            tolerance=0.15,
        ),
    )

    check(
        "Country supplier counts reconcile",
        close(
            countries["supplier_count"].sum(),
            FINDINGS["enterprise"]["total_suppliers"],
        ),
    )

    check(
        "Country shipment value reconciliation",
        close(
            countries["shipment_value_usd"].sum(),
            FINDINGS["enterprise"][
                "total_shipment_value_usd"
            ],
            tolerance=1,
        ),
    )

    countries = countries.sort_values(
        "procurement_share_pct",
        ascending=False,
    )

    register_table(
        "03_geographic_risk.csv",
        countries,
    )

    register_table(
        "04_country_exposure.csv",
        exposure,
    )

    FINDINGS["geographic"] = {
        "countries_assessed": len(countries),
        "largest_exposure_country":
            countries.iloc[0]["country_name"],
        "largest_exposure_share_pct":
            countries.iloc[0]["procurement_share_pct"],
        "top_three_exposure_pct":
            countries.head(3)[
                "procurement_share_pct"
            ].sum(),
        "highest_average_risk_country":
            countries.loc[
                countries[
                    "average_supplier_risk"
                ].idxmax(),
                "country_name",
            ],
    }


# ============================================================
# 6. SUPPLIER AND PRODUCT RISK
# ============================================================

def extract_risk(connection):

    section("PHASE 4: VULNERABILITY ASSESSMENT")

    suppliers = read_csv(
        "supplier_risk_assessment.csv"
    )

    products = read_csv(
        "product_risk_assessment.csv"
    )

    check(
        "Supplier register count",
        len(suppliers)
        == FINDINGS["enterprise"]["total_suppliers"],
    )

    check(
        "Product register count",
        len(products)
        == FINDINGS["enterprise"]["total_products"],
    )

    check(
        "Supplier identifiers unique",
        suppliers["supplier_id"].is_unique,
    )

    check(
        "Product identifiers unique",
        products["product_id"].is_unique,
    )

    check(
        "Supplier risk score bounds",
        suppliers[
            "supplier_risk_score"
        ].between(0, 100).all(),
    )

    check(
        "Product risk score bounds",
        products[
            "product_risk_score"
        ].between(0, 100).all(),
    )

    for frame, score, level, label in [
        (
            suppliers,
            "supplier_risk_score",
            "supplier_risk_level",
            "Supplier",
        ),
        (
            products,
            "product_risk_score",
            "product_risk_level",
            "Product",
        ),
    ]:

        expected = pd.cut(
            frame[score],
            bins=[
                -np.inf,
                25,
                50,
                75,
                np.inf,
            ],
            labels=RISK_ORDER,
            right=False,
        ).astype(str)

        # Allow rounding differences immediately
        # around published risk band boundaries.

        mismatches = expected.ne(
            frame[level].astype(str)
        )

        boundary_distance = np.min(
            np.abs(
                frame[score].to_numpy()[:, None]
                - np.array([25, 50, 75])
            ),
            axis=1,
        )

        check(
            f"{label} risk band consistency",
            (
                ~mismatches
                | (boundary_distance <= 0.01)
            ).all(),
        )

    high_suppliers = suppliers[
        suppliers["supplier_risk_level"].isin(
            ["High", "Critical"]
        )
    ]

    high_products = products[
        products["product_risk_level"].isin(
            ["High", "Critical"]
        )
    ]

    weights = products[
        "monthly_demand_value_usd"
    ]

    check(
        "Positive enterprise weighting denominator",
        weights.sum() > 0,
    )

    enterprise_score = np.average(
        products["product_risk_score"],
        weights=weights,
    )

    distribution = read_csv(
        "risk_distribution.csv"
    )

    check(
        "Supplier risk distribution reconciles",
        distribution["supplier_count"].sum()
        == len(suppliers),
    )

    check(
        "Product risk distribution reconciles",
        distribution["product_count"].sum()
        == len(products),
    )

    suppliers = suppliers.sort_values(
        "supplier_risk_score",
        ascending=False,
    )

    products = products.sort_values(
        "product_risk_score",
        ascending=False,
    )

    register_table(
        "05_supplier_risk_register.csv",
        suppliers,
    )

    register_table(
        "06_product_risk_register.csv",
        products,
    )

    register_table(
        "07_priority_suppliers.csv",
        high_suppliers.sort_values(
            "supplier_risk_score",
            ascending=False,
        ),
    )

    register_table(
        "08_priority_products.csv",
        high_products.sort_values(
            "product_risk_score",
            ascending=False,
        ),
    )

    register_table(
        "09_risk_distribution.csv",
        distribution,
    )

    register_table(
        "10_risk_dimension_analysis.csv",
        read_csv("risk_dimension_analysis.csv"),
    )

    inventory = connection.execute("""
        SELECT *
        FROM vw_latest_inventory
        ORDER BY days_of_inventory
    """).df()

    check(
        "Latest inventory product count",
        len(inventory) == len(products),
    )

    below_safety = inventory[
        inventory["days_of_inventory"]
        < inventory["safety_stock_days"]
    ]

    stockouts = inventory[
        inventory["closing_stock_units"] == 0
    ]

    register_table(
        "11_inventory_vulnerability.csv",
        inventory,
    )

    FINDINGS["risk"] = {
        "enterprise_risk_score":
            round(float(enterprise_score), 2),
        "average_supplier_risk":
            round(
                suppliers["supplier_risk_score"].mean(),
                2,
            ),
        "average_product_risk":
            round(
                products["product_risk_score"].mean(),
                2,
            ),
        "high_or_critical_suppliers":
            len(high_suppliers),
        "high_or_critical_products":
            len(high_products),
        "products_below_safety_stock":
            len(below_safety),
        "products_stocked_out":
            len(stockouts),
        "highest_risk_supplier":
            suppliers.iloc[0]["supplier_id"],
        "highest_supplier_risk_score":
            suppliers.iloc[0]["supplier_risk_score"],
        "highest_risk_product":
            products.iloc[0]["product_id"],
        "highest_product_risk_score":
            products.iloc[0]["product_risk_score"],
    }


# ============================================================
# 7. DISRUPTION SIMULATION
# ============================================================

def extract_simulation():

    section("PHASE 5: DISRUPTION SIMULATION")

    summaries = read_csv(
        "simulation_scenario_summary.csv"
    )

    details = read_csv(
        "simulation_product_details.csv"
    )

    comparisons = read_csv(
        "simulation_strategy_comparison.csv"
    )

    recommendations = read_csv(
        "simulation_recommendations.csv"
    )

    keys = [
        "scenario_name",
        "strategy",
    ]

    check(
        "Scenario count",
        summaries["scenario_name"].nunique() == 6,
    )

    check(
        "Mitigation strategy count",
        summaries["strategy"].nunique() == 4,
    )

    check(
        "Scenario-strategy evaluations",
        len(summaries) == 24,
    )

    check(
        "Unique scenario-strategy combinations",
        not summaries.duplicated(keys).any(),
    )

    expected_details = (
        len(summaries)
        * FINDINGS["enterprise"]["total_products"]
    )

    check(
        "Product-level simulation evaluations",
        len(details) == expected_details,
    )

    check(
        "Unique product-level evaluations",
        not details.duplicated(
            keys + ["product_id"]
        ).any(),
    )

    metrics = [
        "scenario_demand_units",
        "supply_loss_units",
        "pre_mitigation_shortage_units",
        "final_shortage_units",
        "revenue_exposure_usd",
        "lost_contribution_margin_usd",
        "mitigation_cost_usd",
        "total_economic_impact_usd",
        "net_mitigation_benefit_usd",
    ]

    aggregated = details.groupby(
        keys,
        as_index=False,
    )[metrics].sum()

    merged = summaries.merge(
        aggregated,
        on=keys,
        suffixes=("_summary", "_detail"),
        validate="one_to_one",
    )

    check(
        "Simulation reconciliation coverage",
        len(merged) == len(summaries),
    )

    for metric in metrics:

        check(
            f"Simulation aggregate: {metric}",
            np.allclose(
                merged[f"{metric}_summary"],
                merged[f"{metric}_detail"],
                atol=1,
                rtol=0,
            ),
        )

    check(
        "Simulation economic impact identity",
        np.allclose(
            summaries["total_economic_impact_usd"],
            summaries["lost_contribution_margin_usd"]
            + summaries["mitigation_cost_usd"],
            atol=0.05,
            rtol=0,
        ),
    )

    check(
        "Simulation shortage bounds",
        (
            summaries["final_shortage_units"]
            >= 0
        ).all(),
    )

    check(
        "Simulation fulfilment bounds",
        summaries[
            "fulfilment_rate_pct"
        ].between(0, 100).all(),
    )

    expected_fulfilment = (
        1
        - summaries["final_shortage_units"]
        / summaries["scenario_demand_units"]
    ) * 100

    check(
        "Simulation fulfilment reconciliation",
        np.allclose(
            summaries["fulfilment_rate_pct"],
            expected_fulfilment,
            atol=0.02,
            rtol=0,
        ),
    )

    baseline = summaries[
        summaries["strategy"] == "No Mitigation"
    ].copy()

    check(
        "Baseline coverage",
        len(baseline) == 6,
    )

    best = summaries.sort_values(
        [
            "total_economic_impact_usd",
            "final_shortage_units",
        ]
    ).groupby(
        "scenario_name",
        as_index=False,
    ).head(1)

    baseline_fields = baseline[
        [
            "scenario_name",
            "total_economic_impact_usd",
            "final_shortage_units",
            "fulfilment_rate_pct",
        ]
    ].rename(
        columns={
            "total_economic_impact_usd":
                "baseline_impact_usd",
            "final_shortage_units":
                "baseline_shortage_units",
            "fulfilment_rate_pct":
                "baseline_fulfilment_pct",
        }
    )

    decisions = best.merge(
        baseline_fields,
        on="scenario_name",
        validate="one_to_one",
    )

    decisions["economic_savings_usd"] = (
        decisions["baseline_impact_usd"]
        - decisions["total_economic_impact_usd"]
    )

    decisions["economic_savings_pct"] = (
        decisions["economic_savings_usd"]
        / decisions["baseline_impact_usd"].replace(
            0,
            np.nan,
        )
        * 100
    )

    decisions["shortage_reduction_units"] = (
        decisions["baseline_shortage_units"]
        - decisions["final_shortage_units"]
    )

    decisions["fulfilment_improvement_pp"] = (
        decisions["fulfilment_rate_pct"]
        - decisions["baseline_fulfilment_pct"]
    )

    decisions = decisions.sort_values(
        "baseline_impact_usd",
        ascending=False,
    )

    check(
        "Recommendation coverage",
        len(recommendations) == 6,
    )

    recommendation_check = decisions.merge(
        recommendations[
            [
                "scenario_name",
                "lowest_economic_impact_usd",
            ]
        ],
        on="scenario_name",
        validate="one_to_one",
    )

    check(
        "Lowest economic impact reconciliation",
        len(recommendation_check) == 6
        and np.allclose(
            recommendation_check[
                "total_economic_impact_usd"
            ],
            recommendation_check[
                "lowest_economic_impact_usd"
            ],
            atol=0.05,
            rtol=0,
        ),
    )

    register_table(
        "12_simulation_scenarios.csv",
        summaries,
    )

    register_table(
        "13_strategy_comparison.csv",
        comparisons,
    )

    register_table(
        "14_recommended_strategies.csv",
        recommendations,
    )

    register_table(
        "15_economic_strategy_analysis.csv",
        decisions,
    )

    worst = decisions.iloc[0]

    FINDINGS["simulation"] = {
        "scenarios_assessed": 6,
        "strategies_assessed": 4,
        "scenario_strategy_evaluations":
            len(summaries),
        "product_level_evaluations":
            len(details),
        "worst_baseline_scenario":
            worst["scenario_name"],
        "worst_baseline_impact_usd":
            worst["baseline_impact_usd"],
        "worst_baseline_shortage_units":
            worst["baseline_shortage_units"],
        "lowest_cost_strategy":
            worst["strategy"],
        "mitigated_impact_usd":
            worst["total_economic_impact_usd"],
        "economic_savings_usd":
            worst["economic_savings_usd"],
        "economic_savings_pct":
            worst["economic_savings_pct"],
        "mitigated_shortage_units":
            worst["final_shortage_units"],
        "mitigated_fulfilment_pct":
            worst["fulfilment_rate_pct"],
    }


# ============================================================
# 8. PREDICTIVE INTELLIGENCE
# ============================================================

def extract_predictive():

    section("PHASE 6: PREDICTIVE INTELLIGENCE")

    performance = read_csv(
        "ml_model_performance.csv"
    )

    partitions = read_csv(
        "ml_data_partitions.csv"
    )

    importance = read_csv(
        "ml_feature_importance.csv"
    )

    capacity = read_csv(
        "ml_review_capacity.csv"
    )

    distribution = read_csv(
        "ml_risk_distribution.csv"
    )

    performance["partition"] = (
        performance["partition"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    validation = performance[
        performance["partition"] == "validation"
    ]

    testing = performance[
        performance["partition"] == "test"
    ]

    check(
        "Validation model count",
        len(validation) == 2,
    )

    check(
        "Held-out model count",
        len(testing) == 2,
    )

    champion_validation = validation.sort_values(
        ["pr_auc", "roc_auc"],
        ascending=False,
    ).iloc[0]

    champion_name = champion_validation["model"]

    champion = testing[
        testing["model"] == champion_name
    ].iloc[0]

    for metric in [
        "accuracy",
        "precision",
        "recall",
        "f1_score",
        "roc_auc",
        "pr_auc",
        "brier_score",
    ]:

        check(
            f"Predictive metric bounds: {metric}",
            performance[metric].between(0, 1).all(),
        )

    test_partition = partitions[
        partitions["partition"]
        .astype(str)
        .str.lower()
        .eq("test")
    ].iloc[0]

    test_records = int(
        test_partition["record_count"]
    )

    check(
        "Predictive risk distribution coverage",
        distribution["shipment_count"].sum()
        == test_records,
    )

    check(
        "Review capacity within test population",
        capacity["shipments_reviewed"]
        .between(0, test_records)
        .all(),
    )

    tn = champion["true_negatives"]
    fp = champion["false_positives"]
    fn = champion["false_negatives"]
    tp = champion["true_positives"]

    check(
        "Champion confusion matrix coverage",
        tn + fp + fn + tp == test_records,
    )

    check(
        "Champion actual disruption count",
        tp + fn
        == test_partition["disrupted_shipments"],
    )

    check(
        "Champion accuracy reconciliation",
        close(
            (tn + tp) / test_records,
            champion["accuracy"],
            tolerance=0.000002,
        ),
    )

    check(
        "Champion precision reconciliation",
        close(
            tp / (tp + fp) if tp + fp else 0,
            champion["precision"],
            tolerance=0.000002,
        ),
    )

    check(
        "Champion recall reconciliation",
        close(
            tp / (tp + fn) if tp + fn else 0,
            champion["recall"],
            tolerance=0.000002,
        ),
    )

    baseline_ap = (
        test_partition["disrupted_shipments"]
        / test_records
    )

    top_features = importance[
        importance["model"] == champion_name
    ].sort_values(
        "rank"
    ).head(5)

    register_table(
        "16_predictive_model_performance.csv",
        performance,
    )

    register_table(
        "17_predictive_feature_importance.csv",
        importance,
    )

    register_table(
        "18_review_capacity.csv",
        capacity,
    )

    register_table(
        "19_predictive_risk_distribution.csv",
        distribution,
    )

    register_table(
        "20_predictive_data_partitions.csv",
        partitions,
    )

    FINDINGS["predictive"] = {
        "champion_model": champion_name,
        "test_records": test_records,
        "classification_threshold":
            champion["threshold"],
        "accuracy": champion["accuracy"],
        "precision": champion["precision"],
        "recall": champion["recall"],
        "f1_score": champion["f1_score"],
        "roc_auc": champion["roc_auc"],
        "average_precision": champion["pr_auc"],
        "baseline_average_precision":
            baseline_ap,
        "brier_score": champion["brier_score"],
        "top_features":
            top_features["feature"].tolist(),
        "operational_readiness":
            "Research and demonstration only",
    }


# ============================================================
# 9. FINANCIAL EXPOSURE
# ============================================================

def extract_financial(connection):

    section("PHASE 7: FINANCIAL EXPOSURE")

    financial = connection.execute("""
        SELECT *
        FROM vw_financial_exposure
        ORDER BY total_procurement_value_usd DESC
    """).df()

    check(
        "Financial exposure product coverage",
        len(financial)
        == FINDINGS["enterprise"]["total_products"],
    )

    check(
        "Financial procurement reconciliation",
        close(
            financial[
                "total_procurement_value_usd"
            ].sum(),
            FINDINGS["enterprise"][
                "total_shipment_value_usd"
            ],
            tolerance=1,
        ),
    )

    check(
        "Financial disruption count reconciliation",
        financial["disrupted_shipments"].sum()
        == FINDINGS["enterprise"][
            "disrupted_shipments"
        ],
    )

    check(
        "Financial exposure non-negative",
        (
            financial[
                "disrupted_shipment_value_usd"
            ] >= 0
        ).all(),
    )

    register_table(
        "21_financial_exposure.csv",
        financial,
    )

    FINDINGS["financial"] = {
        "total_procurement_value_usd":
            financial[
                "total_procurement_value_usd"
            ].sum(),
        "disrupted_shipment_value_usd":
            financial[
                "disrupted_shipment_value_usd"
            ].sum(),
        "unreceived_goods_value_usd":
            financial[
                "unreceived_goods_value_usd"
            ].sum(),
        "total_freight_cost_usd":
            financial[
                "total_freight_cost_usd"
            ].sum(),
        "interpretation":
            "Exposure values are not realized losses.",
    }


# ============================================================
# 10. SOURCE INTEGRITY
# ============================================================

def validate_integrity():

    section("PHASE 8: SOURCE INTEGRITY")

    for relative_path, source in SOURCES.items():

        path = ROOT / relative_path

        unchanged = (
            path.is_file()
            and hash_file(path) == source["sha256"]
        )

        check(
            f"Source unchanged: {source['filename']}",
            unchanged,
        )


# ============================================================
# 11. EVIDENCE PUBLICATION
# ============================================================

def publish_evidence():

    section("PHASE 9: EVIDENCE PUBLICATION")

    ARCHIVE.mkdir(
        parents=True,
        exist_ok=True,
    )

    validation = pd.DataFrame(CHECKS)

    validation.to_csv(
        ARCHIVE / "evidence_validation.csv",
        index=False,
    )

    failures = validation[
        validation["status"] == "FAIL"
    ]

    failures.to_csv(
        ARCHIVE / "failed_controls.csv",
        index=False,
    )

    manifest = pd.DataFrame([
        {
            "relative_path": relative_path,
            **source,
        }
        for relative_path, source in SOURCES.items()
    ])

    manifest.to_csv(
        ARCHIVE / "source_manifest.csv",
        index=False,
    )

    passed = int(
        validation["status"].eq("PASS").sum()
    )

    failed = len(failures)

    success = failed == 0

    summary = {
        "project": "CHENQO PharmaRisk Intelligence",
        "stage": "09F.2",
        "run_id": RUN_ID,
        "data_classification": "Synthetic",
        "sources_assessed": len(SOURCES),
        "controls_assessed": len(validation),
        "controls_passed": passed,
        "controls_failed": failed,
        "tables_prepared": len(TABLES),
        "tables_published":
            len(TABLES) if success else 0,
        "technical_validation_passed": success,
        "source_database_modified": False,
        "ready_for_executive_report": success,
        "archive": str(ARCHIVE),
    }

    if success:

        TABLE_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        EVIDENCE_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        archive_tables = ARCHIVE / "tables"

        archive_tables.mkdir(
            exist_ok=True,
        )

        for filename, dataframe in TABLES.items():

            archive_file = archive_tables / filename

            dataframe.to_csv(
                archive_file,
                index=False,
            )

            shutil.copy2(
                archive_file,
                TABLE_DIR / filename,
            )

        write_json(
            ARCHIVE / "executive_findings.json",
            FINDINGS,
        )

        shutil.copy2(
            ARCHIVE / "executive_findings.json",
            EVIDENCE_DIR / "executive_findings.json",
        )

        shutil.copy2(
            ARCHIVE / "source_manifest.csv",
            EVIDENCE_DIR / "source_manifest.csv",
        )

        shutil.copy2(
            ARCHIVE / "evidence_validation.csv",
            EVIDENCE_DIR / "evidence_validation.csv",
        )

    write_json(
        ARCHIVE / "evidence_summary.json",
        summary,
    )

    if success:

        shutil.copy2(
            ARCHIVE / "evidence_summary.json",
            EVIDENCE_DIR / "evidence_summary.json",
        )

    section(
        "EXECUTIVE EVIDENCE EXTRACTION COMPLETION"
    )

    print(f"Run ID              : {RUN_ID}")
    print(f"Sources assessed    : {len(SOURCES)}")
    print(f"Controls assessed   : {len(validation)}")
    print(f"Controls passed     : {passed}")
    print(f"Controls failed     : {failed}")
    print(f"Tables prepared     : {len(TABLES)}")
    print(
        f"Tables published    : "
        f"{len(TABLES) if success else 0}"
    )
    print(
        f"Technical status    : "
        f"{'PASS' if success else 'FAIL'}"
    )
    print(
        f"Ready for Stage 09F.3: {success}"
    )
    print(f"Archive             : {ARCHIVE}")

    if success:

        print(
            "\nExecutive findings:"
        )

        print(
            json.dumps(
                FINDINGS,
                indent=4,
                default=json_default,
            )
        )

    return 0 if success else 1


# ============================================================
# 12. MAIN EXECUTION
# ============================================================

def main():

    section("CHENQO PHARMARISK INTELLIGENCE")

    print(
        "STAGE 09F.2: EXECUTIVE EVIDENCE EXTRACTION"
    )

    connection = None

    try:

        validate_sources()

        connection = duckdb.connect(
            str(DATABASE),
            read_only=True,
        )

        extract_enterprise(connection)

        extract_geographic(connection)

        extract_risk(connection)

        extract_simulation()

        extract_predictive()

        extract_financial(connection)

    except Exception as error:

        check(
            "Execution completed without exception",
            False,
            f"{type(error).__name__}: {error}",
        )

    finally:

        if connection is not None:
            connection.close()

    validate_integrity()

    return publish_evidence()


if __name__ == "__main__":

    raise SystemExit(main())
