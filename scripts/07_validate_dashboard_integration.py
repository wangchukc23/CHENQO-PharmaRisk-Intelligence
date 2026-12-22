
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Stage 07H: Dashboard Integration Validation
Version: 1.0
Turning Data into Tomorrow
============================================================
"""

import sys
import json
import hashlib
import importlib
import traceback
import time
import ast

from pathlib import Path
from datetime import datetime, timezone

import pandas as pd
import numpy as np
import duckdb

from streamlit.testing.v1 import AppTest


# ==========================================================
# 1. PROJECT CONFIGURATION
# ==========================================================

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

DATA = ROOT / "data" / "processed"

DATABASE = (
    ROOT / "database" / "pharmarisk.duckdb"
)

OUTPUT = ROOT / "reports" / "validation"

OUTPUT.mkdir(
    parents=True,
    exist_ok=True,
)

RUN_ID = datetime.now(timezone.utc).strftime(
    "%Y%m%d_%H%M%S_%f"
)

ARCHIVE = OUTPUT / RUN_ID

ARCHIVE.mkdir(
    parents=True,
    exist_ok=False,
)

START = time.perf_counter()

CHECKS = []


# ==========================================================
# 2. APPLICATION CONFIGURATION
# ==========================================================

PAGES = {
    "Executive Command Center":
        "executive",

    "Global Risk Intelligence":
        "global_risk",

    "Supplier & Product Intelligence":
        "supplier",

    "Disruption Scenario Laboratory":
        "scenario",

    "Predictive Intelligence":
        "predictive",

    "Financial & Decision Intelligence":
        "financial",
}

EXPECTED_VIEWS = [
    "vw_executive_kpis",
    "vw_monthly_shipments",
    "vw_supplier_performance",
    "vw_country_exposure",
    "vw_product_concentration",
    "vw_latest_inventory",
    "vw_monthly_shortages",
    "vw_disruption_reasons",
    "vw_prediction_dataset",
    "vw_financial_exposure",
]

VALIDATION_FILES = {
    "data_validation_report.csv": 30,
    "database_validation.csv": 37,
    "risk_validation_report.csv": 20,
    "simulation_validation_report.csv": 208,
    "ml_validation_report.csv": 33,
}


# ==========================================================
# 3. VALIDATION UTILITIES
# ==========================================================

def check(
    category,
    control,
    condition,
    expected="",
    actual="",
):

    passed = bool(condition)

    status = "PASS" if passed else "FAIL"

    CHECKS.append({
        "category": category,
        "control": control,
        "expected": str(expected),
        "actual": str(actual),
        "status": status,
    })

    print(
        f"[{status}] "
        f"{category} | {control}"
    )

    if not passed:

        print(f"       Expected: {expected}")
        print(f"       Actual:   {actual}")

    return passed


def close_enough(
    actual,
    expected,
    tolerance=0.05,
):

    return abs(
        float(actual) - float(expected)
    ) <= tolerance


def fingerprint(path):

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024),
            b"",
        ):

            digest.update(block)

    return digest.hexdigest()


def run_phase(name, function):

    print("\n" + "=" * 70)
    print(name)
    print("=" * 70)

    try:

        function()

    except Exception as error:

        check(
            name,
            "Phase execution",
            False,
            "Successful execution",
            repr(error),
        )

        traceback.print_exc()


# ==========================================================
# 4. SOURCE DATA PROTECTION
# ==========================================================

def protected_files():

    files = []

    for directory in [
        ROOT / "data" / "raw",
        ROOT / "data" / "processed",
        ROOT / "models" / "trained",
    ]:

        if directory.exists():

            files.extend(
                path
                for path in directory.rglob("*")
                if path.is_file()
            )

    if DATABASE.is_file():

        files.append(DATABASE)

    return sorted(set(files))


def create_snapshot():

    return {
        str(path.relative_to(ROOT)):
            fingerprint(path)

        for path in protected_files()
    }


BEFORE = create_snapshot()


# ==========================================================
# 5. APPLICATION FILE VALIDATION
# ==========================================================

def validate_files():

    required = [
        ROOT / "app.py",
        ROOT / "requirements.txt",
        ROOT / ".gitignore",

        ROOT / ".streamlit" / "config.toml",

        ROOT / "assets" / "styles"
        / "dashboard.css",

        ROOT / "dashboards" / "__init__.py",

        ROOT / "dashboards" / "common.py",

        DATABASE,
    ]

    required.extend(
        ROOT / "dashboards" / f"{module}.py"

        for module in PAGES.values()
    )

    for path in required:

        check(
            "Architecture",
            str(path.relative_to(ROOT)),
            path.is_file(),
            "File exists",
            path.is_file(),
        )


# ==========================================================
# 6. PYTHON SYNTAX VALIDATION
# ==========================================================

def validate_syntax():

    files = [
        ROOT / "app.py"
    ]

    for directory in [
        "dashboards",
        "analytics",
        "models",
        "simulation",
        "scripts",
    ]:

        folder = ROOT / directory

        if folder.exists():

            files.extend(
                folder.rglob("*.py")
            )

    for path in sorted(set(files)):

        try:

            source = path.read_text(
                encoding="utf-8-sig"
            )

            compile(
                source,
                str(path),
                "exec",
            )

            check(
                "Python Syntax",
                str(path.relative_to(ROOT)),
                True,
                "Valid Python",
                "Valid Python",
            )

        except Exception as error:

            check(
                "Python Syntax",
                str(path.relative_to(ROOT)),
                False,
                "Valid Python",
                repr(error),
            )


# ==========================================================
# 7. REQUIRED ANALYTICAL FILES
# ==========================================================

def validate_required_files():

    tree = ast.parse(
        (ROOT / "app.py").read_text(
            encoding="utf-8-sig"
        )
    )

    required = None

    for node in tree.body:

        if isinstance(node, ast.Assign):

            for target in node.targets:

                if (
                    isinstance(target, ast.Name)
                    and target.id == "REQUIRED_FILES"
                ):

                    required = ast.literal_eval(
                        node.value
                    )

    check(
        "Analytical Files",
        "Required files configuration",
        isinstance(required, list),
        "List of required files",
        type(required).__name__,
    )

    if not isinstance(required, list):

        return

    check(
        "Analytical Files",
        "No duplicate required file entries",
        len(required) == len(set(required)),
        len(required),
        len(set(required)),
    )

    for filename in required:

        exists = (
            ROOT / filename
        ).is_file()

        check(
            "Analytical Files",
            filename,
            exists,
            True,
            exists,
        )


# ==========================================================
# 8. MODULE IMPORT VALIDATION
# ==========================================================

def validate_modules():

    for page, module in PAGES.items():

        try:

            imported = importlib.import_module(
                f"dashboards.{module}"
            )

            check(
                "Module Integration",
                f"{page}: import",
                True,
                "Successful import",
                "Successful import",
            )

            render = getattr(
                imported,
                "render",
                None,
            )

            check(
                "Module Integration",
                f"{page}: render function",
                callable(render),
                True,
                callable(render),
            )

        except Exception as error:

            check(
                "Module Integration",
                page,
                False,
                "Successful import",
                repr(error),
            )


# ==========================================================
# 9. DATABASE VALIDATION
# ==========================================================

def validate_database():

    with duckdb.connect(
        str(DATABASE),
        read_only=True,
    ) as connection:

        tables = connection.execute(
            """
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'main'
              AND table_type = 'BASE TABLE'
            """
        ).fetchdf()

        views = connection.execute(
            """
            SELECT table_name
            FROM information_schema.views
            WHERE table_schema = 'main'
            """
        ).fetchdf()

        check(
            "Database",
            "Business table count",
            len(tables) == 6,
            6,
            len(tables),
        )

        existing = set(
            views["table_name"]
        )

        for view in EXPECTED_VIEWS:

            check(
                "Database",
                f"{view}: exists",
                view in existing,
                True,
                view in existing,
            )

            if view in existing:

                count = connection.execute(
                    f"SELECT COUNT(*) FROM {view}"
                ).fetchone()[0]

                check(
                    "Database",
                    f"{view}: queryable",
                    count > 0,
                    "Positive record count",
                    count,
                )

        expected_counts = {
            "countries": 12,
            "suppliers": 120,
            "products": 60,
            "supply_contracts": 180,
            "shipments": 15000,
            "inventory": 720,
        }

        for table, expected in (
            expected_counts.items()
        ):

            actual = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]

            check(
                "Database",
                f"{table}: record count",
                actual == expected,
                expected,
                actual,
            )


# ==========================================================
# 10. HISTORICAL VALIDATION EVIDENCE
# ==========================================================

def validate_previous_controls():

    total = 0
    passed = 0

    for filename, expected in (
        VALIDATION_FILES.items()
    ):

        data = pd.read_csv(
            DATA / filename
        )

        statuses = (
            data["status"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        count = len(data)

        passed_count = int(
            statuses.eq("PASS").sum()
        )

        total += count
        passed += passed_count

        check(
            "Historical Evidence",
            f"{filename}: control count",
            count == expected,
            expected,
            count,
        )

        check(
            "Historical Evidence",
            f"{filename}: all passed",
            passed_count == count,
            count,
            passed_count,
        )

    check(
        "Historical Evidence",
        "Combined historical controls",
        total == 328,
        328,
        total,
    )

    check(
        "Historical Evidence",
        "Combined historical controls passed",
        passed == 328,
        328,
        passed,
    )


# ==========================================================
# 11. EXECUTIVE KPI RECONCILIATION
# ==========================================================

def validate_executive():

    from dashboards.common import query

    from dashboards.executive import (
        calculate_enterprise_risk,
    )

    kpi = query(
        "SELECT * FROM vw_executive_kpis"
    ).iloc[0]

    expected = {
        "total_suppliers": 120,
        "total_products": 60,
        "supplier_countries": 12,
        "total_shipments": 15000,
        "disrupted_shipments": 2706,
        "disruption_rate_pct": 18.04,
        "total_ordered_units": 38900352,
        "total_received_units": 38047599,
        "total_shortage_units": 291404,
    }

    for field, value in expected.items():

        check(
            "Executive Reconciliation",
            field,
            close_enough(
                kpi[field],
                value,
                0.005,
            ),
            value,
            kpi[field],
        )

    check(
        "Executive Reconciliation",
        "Total shipment value",
        close_enough(
            kpi["total_shipment_value_usd"],
            2935661008.77,
        ),
        2935661008.77,
        kpi["total_shipment_value_usd"],
    )

    products = pd.read_csv(
        DATA / "product_risk_assessment.csv"
    )

    score = calculate_enterprise_risk(
        products
    )

    check(
        "Executive Reconciliation",
        "Enterprise vulnerability score",
        round(float(score), 2) == 43.76,
        43.76,
        round(float(score), 2),
    )


# ==========================================================
# 12. GLOBAL RISK RECONCILIATION
# ==========================================================

def validate_global_risk():

    from dashboards.global_risk import (
        load_data,
        calculate_concentration,
    )

    data = load_data()

    expected = {
        "supplier_count": 120,
        "shipment_count": 15000,
        "disrupted_shipments": 2706,
        "procurement_share_pct": 100,
    }

    check(
        "Global Risk",
        "Country coverage",
        len(data) == 12,
        12,
        len(data),
    )

    for field, value in expected.items():

        actual = data[field].sum()

        check(
            "Global Risk",
            field,
            close_enough(actual, value),
            value,
            actual,
        )

    concentration = (
        calculate_concentration(data)
    )

    hhi = concentration["hhi"]

    effective = concentration[
        "effective_countries"
    ]

    check(
        "Global Risk",
        "Geographic HHI range",
        0 < hhi <= 1,
        "0 < HHI <= 1",
        hhi,
    )

    check(
        "Global Risk",
        "Effective country count",
        1 <= effective <= 12 + 1e-9,
        "Between 1 and 12",
        effective,
    )


# ==========================================================
# 13. SUPPLIER AND PRODUCT VALIDATION
# ==========================================================

def validate_risk_registers():

    suppliers = pd.read_csv(
        DATA / "supplier_risk_assessment.csv"
    )

    products = pd.read_csv(
        DATA / "product_risk_assessment.csv"
    )

    for name, data, expected in [
        ("supplier", suppliers, 120),
        ("product", products, 60),
    ]:

        identifier = f"{name}_id"

        score = f"{name}_risk_score"

        level = f"{name}_risk_level"

        check(
            "Risk Registers",
            f"{name}: record count",
            len(data) == expected,
            expected,
            len(data),
        )

        check(
            "Risk Registers",
            f"{name}: unique identifiers",
            data[identifier].is_unique,
            True,
            data[identifier].is_unique,
        )

        check(
            "Risk Registers",
            f"{name}: valid score range",
            data[score].between(0, 100).all(),
            "All scores between 0 and 100",
            data[score].between(0, 100).all(),
        )

        check(
            "Risk Registers",
            f"{name}: valid classifications",
            data[level].isin([
                "Low",
                "Moderate",
                "High",
                "Critical",
            ]).all(),
            True,
            data[level].unique().tolist(),
        )

    high_suppliers = suppliers[
        "supplier_risk_level"
    ].isin([
        "High",
        "Critical",
    ]).sum()

    high_products = products[
        "product_risk_level"
    ].isin([
        "High",
        "Critical",
    ]).sum()

    check(
        "Risk Registers",
        "High or critical suppliers",
        high_suppliers == 9,
        9,
        high_suppliers,
    )

    check(
        "Risk Registers",
        "High or critical products",
        high_products == 19,
        19,
        high_products,
    )


# ==========================================================
# 14. SIMULATION OUTPUT VALIDATION
# ==========================================================

def validate_simulation():

    comparison = pd.read_csv(
        DATA / "simulation_strategy_comparison.csv"
    )

    details = pd.read_csv(
        DATA / "simulation_product_details.csv"
    )

    recommendations = pd.read_csv(
        DATA / "simulation_recommendations.csv"
    )

    check(
        "Simulation",
        "Scenario strategy combinations",
        len(comparison) == 24,
        24,
        len(comparison),
    )

    check(
        "Simulation",
        "Product simulation records",
        len(details) == 1440,
        1440,
        len(details),
    )

    check(
        "Simulation",
        "Scenario recommendations",
        len(recommendations) == 6,
        6,
        len(recommendations),
    )

    counts = comparison.groupby(
        "scenario_name"
    )["strategy"].nunique()

    check(
        "Simulation",
        "Four strategies per scenario",
        len(counts) == 6
        and counts.eq(4).all(),
        "6 scenarios with 4 strategies",
        counts.to_dict(),
    )

    check(
        "Simulation",
        "Unique scenario strategy records",
        not comparison.duplicated([
            "scenario_name",
            "strategy",
        ]).any(),
        True,
        not comparison.duplicated([
            "scenario_name",
            "strategy",
        ]).any(),
    )

    check(
        "Simulation",
        "Valid fulfilment rates",
        comparison[
            "fulfilment_rate_pct"
        ].between(0, 100).all(),
        True,
        comparison[
            "fulfilment_rate_pct"
        ].between(0, 100).all(),
    )

    calculated = (
        comparison[
            "lost_contribution_margin_usd"
        ]
        + comparison["mitigation_cost_usd"]
    )

    difference = (
        calculated
        - comparison[
            "total_economic_impact_usd"
        ]
    ).abs().max()

    check(
        "Simulation",
        "Economic impact identity",
        difference <= 0.05,
        "Maximum difference <= $0.05",
        difference,
    )

    baseline = comparison[
        comparison["strategy"]
        == "No Mitigation"
    ]

    worst = baseline[
        "total_economic_impact_usd"
    ].max()

    check(
        "Simulation",
        "Worst baseline economic impact",
        close_enough(
            worst,
            127845007.10,
        ),
        127845007.10,
        worst,
    )


# ==========================================================
# 15. PREDICTIVE INTELLIGENCE VALIDATION
# ==========================================================

def validate_predictive():

    from dashboards.predictive import (
        load_data,
        get_champion,
    )

    data = load_data()

    champion, result = get_champion(
        data["performance"]
    )

    predictions = data["predictions"]

    check(
        "Predictive Intelligence",
        "Champion model",
        champion == "Logistic Regression",
        "Logistic Regression",
        champion,
    )

    check(
        "Predictive Intelligence",
        "Test predictions",
        len(predictions) == 2347,
        2347,
        len(predictions),
    )

    expected = {
        "roc_auc": 0.589133,
        "pr_auc": 0.232525,
        "recall": 0.592138,
        "f1_score": 0.316273,
        "threshold": 0.166076,
    }

    for metric, value in expected.items():

        actual = float(result[metric])

        check(
            "Predictive Intelligence",
            metric,
            close_enough(
                actual,
                value,
                0.000001,
            ),
            value,
            actual,
        )

    check(
        "Predictive Intelligence",
        "Valid probability range",
        predictions[
            "disruption_probability"
        ].between(0, 1).all(),
        True,
        predictions[
            "disruption_probability"
        ].between(0, 1).all(),
    )

    check(
        "Predictive Intelligence",
        "Unique shipment identifiers",
        predictions[
            "shipment_id"
        ].is_unique,
        True,
        predictions[
            "shipment_id"
        ].is_unique,
    )

    actual = predictions[
        "disruption_flag"
    ].astype(int)

    predicted = predictions[
        "predicted_disruption"
    ].astype(int)

    counts = {
        "true_negatives":
            ((actual == 0) & (predicted == 0)).sum(),

        "false_positives":
            ((actual == 0) & (predicted == 1)).sum(),

        "false_negatives":
            ((actual == 1) & (predicted == 0)).sum(),

        "true_positives":
            ((actual == 1) & (predicted == 1)).sum(),
    }

    for metric, value in counts.items():

        check(
            "Predictive Intelligence",
            metric,
            int(result[metric]) == int(value),
            int(result[metric]),
            int(value),
        )


# ==========================================================
# 16. FINANCIAL INTELLIGENCE VALIDATION
# ==========================================================

def validate_financial():

    from dashboards.financial import (
        load_data,
        calculate_financial_kpis,
        calculate_decision_matrix,
    )

    financial, comparison, recommendations = (
        load_data()
    )

    kpi = calculate_financial_kpis(
        financial
    )

    check(
        "Financial Intelligence",
        "Product coverage",
        len(financial) == 60,
        60,
        len(financial),
    )

    expected = {
        "procurement_value": 2935661008.77,
        "freight_cost": 52199663.80,
        "unreceived_units": 852753,
    }

    for field, value in expected.items():

        check(
            "Financial Intelligence",
            field,
            close_enough(
                kpi[field],
                value,
            ),
            value,
            kpi[field],
        )

    check(
        "Financial Intelligence",
        "Risk score completeness",
        financial[
            "product_risk_score"
        ].notna().all(),
        True,
        financial[
            "product_risk_score"
        ].notna().all(),
    )

    for scenario in comparison[
        "scenario_name"
    ].unique():

        selected = comparison[
            comparison["scenario_name"]
            == scenario
        ]

        for weight in [
            0,
            0.25,
            0.50,
            0.75,
            1,
        ]:

            matrix = calculate_decision_matrix(
                selected,
                weight,
            )

            valid = (
                len(matrix) == 4

                and matrix[
                    "decision_score"
                ].between(
                    -1e-9,
                    100 + 1e-9,
                ).all()

                and matrix[
                    "decision_rank"
                ].tolist() == [1, 2, 3, 4]
            )

            check(
                "Decision Matrix",
                f"{scenario}: "
                f"continuity weight {weight:.0%}",
                valid,
                "4 valid ranked strategies",
                valid,
            )


# ==========================================================
# 17. STREAMLIT APPLICATION RENDERING
# ==========================================================

def validate_application_rendering():

    rendering = []

    for page in PAGES:

        started = time.perf_counter()

        try:

            app = AppTest.from_file(
                str(ROOT / "app.py"),
                default_timeout=120,
            )

            app.run()

            navigation = app.sidebar.radio(
                key="main_navigation"
            )

            navigation.set_value(page).run(
                timeout=120
            )

            errors = [
                str(error.message)
                for error in app.exception
            ]

            error_messages = [
                str(error.value)
                for error in app.error
            ]

            passed = (
                len(errors) == 0
                and len(error_messages) == 0
            )

            check(
                "Application Rendering",
                page,
                passed,
                "No application exceptions "
                "or error messages",
                errors + error_messages,
            )

            rendering.append({
                "page": page,

                "status":
                    "PASS" if passed else "FAIL",

                "metrics": len(app.metric),

                "dataframes": len(app.dataframe),

                "tabs": len(app.tabs),

                "charts":
                    len(app.get("plotly_chart")),

                "exceptions": len(errors),

                "error_messages":
                    len(error_messages),

                "details":
                    " | ".join(
                        errors + error_messages
                    ),

                "execution_seconds": round(
                    time.perf_counter()
                    - started,
                    2,
                ),
            })

        except Exception as error:

            check(
                "Application Rendering",
                page,
                False,
                "Successful rendering",
                repr(error),
            )

            rendering.append({
                "page": page,
                "status": "FAIL",
                "details": repr(error),

                "execution_seconds": round(
                    time.perf_counter()
                    - started,
                    2,
                ),
            })

    pd.DataFrame(rendering).to_csv(
        ARCHIVE / "dashboard_rendering_results.csv",
        index=False,
    )


# ==========================================================
# 18. INTERACTIVE COMPONENT VALIDATION
# ==========================================================

def validate_interactions():

    app = AppTest.from_file(
        str(ROOT / "app.py"),
        default_timeout=120,
    )

    app.run()

    app.sidebar.radio(
        key="main_navigation"
    ).set_value(
        "Financial & Decision Intelligence"
    ).run(timeout=120)

    for weight in [0, 50, 100]:

        app.slider(
            key="financial_continuity_weight"
        ).set_value(
            weight
        ).run(timeout=120)

        errors = [
            str(error.message)
            for error in app.exception
        ]

        check(
            "Interactive Controls",
            f"Financial continuity weight: {weight}",
            not errors and len(app.error) == 0,
            "No rendering errors",
            errors,
        )

    app.sidebar.radio(
        key="main_navigation"
    ).set_value(
        "Predictive Intelligence"
    ).run(timeout=120)

    for risk in [
        "Low",
        "Moderate",
        "High",
        "Critical",
    ]:

        app.multiselect(
            key="ml_register_risk_filter"
        ).set_value([
            risk
        ]).run(timeout=120)

        errors = [
            str(error.message)
            for error in app.exception
        ]

        check(
            "Interactive Controls",
            f"Predictive risk filter: {risk}",
            not errors and len(app.error) == 0,
            "No rendering errors",
            errors,
        )


# ==========================================================
# 19. SOURCE DATA INTEGRITY VALIDATION
# ==========================================================

def validate_source_integrity():

    after = create_snapshot()

    check(
        "Source Protection",
        "Protected file inventory unchanged",
        set(BEFORE) == set(after),
        len(BEFORE),
        len(after),
    )

    records = []

    for filename in sorted(
        set(BEFORE) | set(after)
    ):

        before_hash = BEFORE.get(filename)

        after_hash = after.get(filename)

        unchanged = (
            before_hash is not None
            and before_hash == after_hash
        )

        check(
            "Source Protection",
            filename,
            unchanged,
            "Unchanged SHA-256 fingerprint",
            "Unchanged" if unchanged else "Changed",
        )

        records.append({
            "file": filename,
            "before_sha256": before_hash,
            "after_sha256": after_hash,

            "status":
                "PASS" if unchanged else "FAIL",
        })

    pd.DataFrame(records).to_csv(
        ARCHIVE / "source_integrity_results.csv",
        index=False,
    )


# ==========================================================
# 20. EXECUTE VALIDATION PHASES
# ==========================================================

def main():

    phases = [
        (
            "PHASE 01: Application Architecture",
            validate_files,
        ),
        (
            "PHASE 02: Python Syntax",
            validate_syntax,
        ),
        (
            "PHASE 03: Required Analytical Files",
            validate_required_files,
        ),
        (
            "PHASE 04: Module Integration",
            validate_modules,
        ),
        (
            "PHASE 05: Database Validation",
            validate_database,
        ),
        (
            "PHASE 06: Historical Evidence",
            validate_previous_controls,
        ),
        (
            "PHASE 07: Executive Reconciliation",
            validate_executive,
        ),
        (
            "PHASE 08: Global Risk Reconciliation",
            validate_global_risk,
        ),
        (
            "PHASE 09: Risk Registers",
            validate_risk_registers,
        ),
        (
            "PHASE 10: Simulation Validation",
            validate_simulation,
        ),
        (
            "PHASE 11: Predictive Intelligence",
            validate_predictive,
        ),
        (
            "PHASE 12: Financial Intelligence",
            validate_financial,
        ),
        (
            "PHASE 13: Application Rendering",
            validate_application_rendering,
        ),
        (
            "PHASE 14: Interactive Components",
            validate_interactions,
        ),
        (
            "PHASE 15: Source Data Protection",
            validate_source_integrity,
        ),
    ]

    for name, function in phases:

        run_phase(
            name,
            function,
        )

    results = pd.DataFrame(CHECKS)

    results.to_csv(
        ARCHIVE / "dashboard_integration_validation.csv",
        index=False,
    )

    category_summary = (
        results.groupby([
            "category",
            "status",
        ])
        .size()
        .unstack(fill_value=0)
        .reset_index()
    )

    category_summary.to_csv(
        ARCHIVE / "validation_category_summary.csv",
        index=False,
    )

    failures = results[
        results["status"] == "FAIL"
    ]

    failures.to_csv(
        ARCHIVE / "failed_controls.csv",
        index=False,
    )

    passed = int(
        results["status"].eq("PASS").sum()
    )

    failed = int(
        results["status"].eq("FAIL").sum()
    )

    success = (
        len(results) > 0
        and failed == 0
    )

    summary = {
        "project":
            "CHENQO PharmaRisk Intelligence",

        "stage":
            "07H Dashboard Integration",

        "run_id": RUN_ID,

        "dashboard_pages": len(PAGES),

        "validation_phases": len(phases),

        "controls_assessed": len(results),

        "controls_passed": passed,

        "controls_failed": failed,

        "protected_files": len(BEFORE),

        "automated_integration_passed": success,

        "manual_browser_acceptance_required": True,

        "execution_seconds": round(
            time.perf_counter() - START,
            2,
        ),

        "archive": str(ARCHIVE),

        "data_classification": "Synthetic",
    }

    with (
        ARCHIVE / "integration_summary.json"
    ).open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            summary,
            file,
            indent=4,
        )

    print("\n" + "=" * 75)
    print("DASHBOARD INTEGRATION VALIDATION")
    print("=" * 75)

    for key, value in summary.items():

        print(
            f"{key.replace('_', ' ').title()}: "
            f"{value}"
        )

    if not failures.empty:

        print("\nFAILED CONTROLS")
        print("-" * 75)

        print(
            failures[
                [
                    "category",
                    "control",
                    "actual",
                ]
            ].to_string(index=False)
        )

    print("=" * 75)

    return 0 if success else 1


if __name__ == "__main__":

    sys.exit(main())
