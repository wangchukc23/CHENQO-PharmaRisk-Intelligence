
"""
CHENQO PharmaRisk Intelligence

Stage 09F.4
Automated Executive Chart Generation

Author: Cheki Wangchuk
Version: 1.0.0

Purpose:
    Generate publication-quality executive charts from
    reconciled analytical evidence.

Classification:
    Synthetic demonstration data.
"""

from pathlib import Path
from datetime import datetime
import hashlib
import json
import shutil

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd
from PIL import Image

# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

REPORT_DIR = ROOT / "reports" / "executive"

TABLE_DIR = REPORT_DIR / "tables"

EVIDENCE_DIR = REPORT_DIR / "evidence"

CHART_DIR = REPORT_DIR / "charts"

RUN_ID = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

ARCHIVE = (
    ROOT
    / "reports"
    / "validation"
    / f"Stage09F4_{RUN_ID}"
)

STAGING = ARCHIVE / "charts"

ARCHIVE.mkdir(parents=True, exist_ok=True)

STAGING.mkdir(parents=True, exist_ok=True)

DPI = 300

EXPECTED_CHARTS = 18

COLORS = {
    "navy": "#102B40",
    "teal": "#168B91",
    "mint": "#2DD4BF",
    "green": "#16A34A",
    "amber": "#D4A017",
    "orange": "#EA580C",
    "red": "#DC2626",
    "gray": "#64748B",
    "light_gray": "#E2E8F0",
    "background": "#F1F5F9",
    "white": "#FFFFFF",
}

RISK_ORDER = [
    "Low",
    "Moderate",
    "High",
    "Critical",
]

RISK_COLORS = {
    "Low": COLORS["green"],
    "Moderate": COLORS["amber"],
    "High": COLORS["orange"],
    "Critical": COLORS["red"],
}

CHECKS = []

CHARTS = []

SOURCE_HASHES = {}

# ============================================================
# 2. VISUAL CONFIGURATION
# ============================================================

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 16,
    "axes.titleweight": "bold",
    "axes.titlecolor": COLORS["navy"],
    "axes.labelcolor": COLORS["navy"],
    "axes.labelsize": 11,
    "xtick.color": COLORS["gray"],
    "ytick.color": COLORS["gray"],
    "text.color": COLORS["navy"],
    "axes.edgecolor": COLORS["light_gray"],
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.spines.bottom": False,
    "figure.facecolor": COLORS["white"],
    "axes.facecolor": COLORS["white"],
    "grid.color": COLORS["light_gray"],
    "grid.alpha": 0.65,
    "legend.frameon": False,
    "savefig.facecolor": COLORS["white"],
})

# ============================================================
# 3. SUPPORTING FUNCTIONS
# ============================================================

def check(control, passed, details=""):

    status = "PASS" if bool(passed) else "FAIL"

    CHECKS.append({
        "control": control,
        "status": status,
        "details": str(details),
    })

    print(f"[{status}] {control}")

    if details:
        print(f"       {details}")

def sha256(path):

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()

def register_source(path):

    if not path.is_file():
        raise FileNotFoundError(path)

    if path not in SOURCE_HASHES:
        SOURCE_HASHES[path] = sha256(path)

def load_table(filename):

    path = TABLE_DIR / filename

    register_source(path)

    return pd.read_csv(path)

def load_evidence(filename):

    path = EVIDENCE_DIR / filename

    register_source(path)

    with path.open(
        encoding="utf-8-sig"
    ) as file:

        return json.load(file)

def money(value):

    value = float(value)

    if abs(value) >= 1e9:
        return f"${value / 1e9:,.2f}B"

    if abs(value) >= 1e6:
        return f"${value / 1e6:,.2f}M"

    if abs(value) >= 1e3:
        return f"${value / 1e3:,.1f}K"

    return f"${value:,.2f}"

def integer(value):

    return f"{value:,.0f}"

def percentage(value):

    return f"{value:.2f}%"

def risk_color(score):

    if score < 25:
        return RISK_COLORS["Low"]

    if score < 50:
        return RISK_COLORS["Moderate"]

    if score < 75:
        return RISK_COLORS["High"]

    return RISK_COLORS["Critical"]

def create_figure(
    title,
    subtitle="",
    figsize=(12, 7),
):

    fig, ax = plt.subplots(
        figsize=figsize
    )

    fig.text(
        0.06,
        0.95,
        title,
        fontsize=19,
        fontweight="bold",
        color=COLORS["navy"],
        ha="left",
    )

    fig.text(
        0.06,
        0.905,
        subtitle,
        fontsize=10,
        color=COLORS["gray"],
        ha="left",
    )

    fig.subplots_adjust(
        left=0.20,
        right=0.94,
        top=0.84,
        bottom=0.15,
    )

    ax.set_axisbelow(True)

    return fig, ax

def footer(fig, source):

    fig.text(
        0.06,
        0.055,
        "CHENQO | PharmaRisk Intelligence",
        fontsize=9,
        fontweight="bold",
        color=COLORS["teal"],
    )

    fig.text(
        0.06,
        0.027,
        f"Source: {source} | Synthetic demonstration data",
        fontsize=8,
        color=COLORS["gray"],
    )

def save_chart(
    fig,
    filename,
    title,
    source,
):

    path = STAGING / filename

    footer(fig, source)

    fig.savefig(
        path,
        dpi=DPI,
        facecolor=COLORS["white"],
    )

    plt.close(fig)

    with Image.open(path) as image:

        width, height = image.size

        image_format = image.format

        image.verify()

    check(
        f"{filename}: PNG format",
        image_format == "PNG",
    )

    check(
        f"{filename}: publication resolution",
        width >= 2400 and height >= 1500,
        f"{width} x {height}",
    )

    check(
        f"{filename}: non-empty",
        path.stat().st_size > 0,
    )

    CHARTS.append({
        "filename": filename,
        "title": title,
        "source": source,
        "width": width,
        "height": height,
        "dpi_requested": DPI,
        "size_bytes": path.stat().st_size,
        "sha256": sha256(path),
    })

    print(f"Generated: {filename}")

def horizontal_bars(
    ax,
    labels,
    values,
    colors,
    formatter=integer,
):

    labels = list(labels)

    values = np.asarray(
        values,
        dtype=float,
    )

    bars = ax.barh(
        labels,
        values,
        color=colors,
        height=0.58,
    )

    ax.invert_yaxis()

    ax.grid(
        axis="x",
        linestyle="--",
    )

    maximum = max(
        float(values.max()),
        1,
    )

    ax.set_xlim(
        0,
        maximum * 1.25,
    )

    for bar, value in zip(
        bars,
        values,
    ):

        ax.text(
            value + maximum * 0.018,
            bar.get_y()
            + bar.get_height() / 2,
            formatter(value),
            va="center",
            fontsize=10,
            fontweight="bold",
        )

    return bars

# ============================================================
# 4. ENTERPRISE VULNERABILITY INDEX
# ============================================================

def chart_enterprise_risk(findings):

    score = findings["risk"][
        "enterprise_risk_score"
    ]

    fig, ax = create_figure(
        "Enterprise Supply Chain Vulnerability",
        "Pharmaceutical Supply Chain Vulnerability Index",
        figsize=(12, 6),
    )

    segments = [
        ("Low", 0, 25),
        ("Moderate", 25, 50),
        ("High", 50, 75),
        ("Critical", 75, 100),
    ]

    for label, start, end in segments:

        ax.barh(
            0,
            end - start,
            left=start,
            height=0.32,
            color=RISK_COLORS[label],
        )

        ax.text(
            (start + end) / 2,
            -0.30,
            label,
            ha="center",
            fontweight="bold",
        )

    ax.scatter(
        score,
        0,
        s=350,
        color=COLORS["navy"],
        edgecolor="white",
        linewidth=2,
        zorder=5,
    )

    ax.text(
        score,
        0.38,
        f"{score:.2f} / 100",
        ha="center",
        fontsize=26,
        fontweight="bold",
    )

    ax.set_xlim(0, 100)

    ax.set_ylim(-0.65, 0.8)

    ax.set_yticks([])

    ax.set_xticks(
        [0, 25, 50, 75, 100]
    )

    save_chart(
        fig,
        "01_enterprise_vulnerability.png",
        "Enterprise Vulnerability Index",
        "executive_findings.json",
    )

# ============================================================
# 5. OPERATIONAL PERFORMANCE
# ============================================================

def chart_operational_performance(findings):

    enterprise = findings["enterprise"]

    fig, ax = create_figure(
        "Operational Performance Assessment",
        "Delivery reliability and shipment quantity fulfilment",
    )

    horizontal_bars(
        ax,
        [
            "Shipment fill rate",
            "On-time delivery",
            "Disruption rate",
        ],
        [
            enterprise["shipment_fill_rate_pct"],
            enterprise["on_time_delivery_pct"],
            enterprise["disruption_rate_pct"],
        ],
        [
            COLORS["teal"],
            COLORS["amber"],
            COLORS["red"],
        ],
        percentage,
    )

    ax.set_xlabel("Percentage")

    save_chart(
        fig,
        "02_operational_performance.png",
        "Operational Performance",
        "01_enterprise_performance.csv",
    )

# ============================================================
# 6. MONTHLY DISRUPTION TREND
# ============================================================

def chart_monthly_disruption():

    data = load_table(
        "02_monthly_performance.csv"
    )

    data["month"] = pd.to_datetime(
        data["month"]
    )

    data = data.sort_values("month")

    fig, ax = create_figure(
        "Monthly Shipment Disruption Trend",
        "Historical disruption rates across the synthetic shipment portfolio",
    )

    ax.plot(
        data["month"],
        data["disruption_rate_pct"],
        color=COLORS["teal"],
        linewidth=2.5,
        marker="o",
        markersize=4,
    )

    ax.fill_between(
        data["month"],
        data["disruption_rate_pct"],
        alpha=0.10,
        color=COLORS["teal"],
    )

    weighted_average = (
        data["disrupted_shipments"].sum()
        / data["shipment_count"].sum()
        * 100
    )

    ax.axhline(
        weighted_average,
        color=COLORS["orange"],
        linestyle="--",
        label=(
            f"Overall rate: "
            f"{weighted_average:.2f}%"
        ),
    )

    ax.set_ylabel("Disruption rate (%)")

    ax.set_ylim(bottom=0)

    ax.grid(axis="y")

    ax.legend(loc="upper right")

    fig.autofmt_xdate(rotation=30)

    save_chart(
        fig,
        "03_monthly_disruption_trend.png",
        "Monthly Disruption Trend",
        "02_monthly_performance.csv",
    )

# ============================================================
# 7. GEOGRAPHIC PROCUREMENT EXPOSURE
# ============================================================

def chart_geographic_exposure():

    data = load_table(
        "03_geographic_risk.csv"
    ).sort_values(
        "procurement_share_pct",
        ascending=False,
    )

    fig, ax = create_figure(
        "Geographic Procurement Exposure",
        "Country share of total procurement shipment value",
        figsize=(12, 8),
    )

    horizontal_bars(
        ax,
        data["country_name"],
        data["procurement_share_pct"],
        [
            COLORS["orange"] if index == 0
            else COLORS["teal"]
            for index in range(len(data))
        ],
        percentage,
    )

    ax.set_xlabel("Procurement exposure (%)")

    save_chart(
        fig,
        "04_geographic_procurement_exposure.png",
        "Geographic Procurement Exposure",
        "03_geographic_risk.csv",
    )

# ============================================================
# 8. GEOGRAPHIC RISK MATRIX
# ============================================================

def chart_geographic_matrix():

    data = load_table(
        "03_geographic_risk.csv"
    )

    fig, ax = create_figure(
        "Geographic Risk and Exposure Matrix",
        "Procurement dependency versus average supplier vulnerability",
    )

    sizes = (
        data["supplier_count"]
        / data["supplier_count"].max()
        * 650
        + 60
    )

    ax.scatter(
        data["procurement_share_pct"],
        data["average_supplier_risk"],
        s=sizes,
        c=[
            risk_color(value)
            for value in
            data["average_supplier_risk"]
        ],
        alpha=0.78,
        edgecolor="white",
        linewidth=1,
    )

    for _, row in data.iterrows():

        ax.annotate(
            row["country_code"],
            (
                row["procurement_share_pct"],
                row["average_supplier_risk"],
            ),
            xytext=(5, 6),
            textcoords="offset points",
            fontsize=9,
        )

    ax.axvline(
        data["procurement_share_pct"].median(),
        linestyle="--",
        color=COLORS["gray"],
        alpha=0.6,
    )

    ax.axhline(
        data["average_supplier_risk"].median(),
        linestyle="--",
        color=COLORS["gray"],
        alpha=0.6,
    )

    ax.set_xlabel("Procurement exposure (%)")

    ax.set_ylabel("Average supplier risk score")

    ax.margins(x=0.15, y=0.20)

    ax.grid(alpha=0.3)

    save_chart(
        fig,
        "05_geographic_risk_matrix.png",
        "Geographic Risk Matrix",
        "03_geographic_risk.csv",
    )

# ============================================================
# 9. RISK DISTRIBUTION CHARTS
# ============================================================

def chart_risk_distribution(
    column,
    title,
    filename,
):

    data = load_table(
        "09_risk_distribution.csv"
    )

    data = (
        data.set_index("risk_level")
        .reindex(RISK_ORDER)
        .fillna(0)
    )

    fig, ax = create_figure(
        title,
        "Distribution across mathematical vulnerability categories",
    )

    values = data[column].to_numpy()

    bars = ax.bar(
        RISK_ORDER,
        values,
        color=[
            RISK_COLORS[level]
            for level in RISK_ORDER
        ],
        width=0.58,
    )

    total = values.sum()

    for bar, value in zip(
        bars,
        values,
    ):

        share = (
            value / total * 100
            if total else 0
        )

        ax.text(
            bar.get_x()
            + bar.get_width() / 2,
            value + max(values) * 0.035,
            f"{value:.0f}\n({share:.1f}%)",
            ha="center",
            fontweight="bold",
        )

    ax.set_ylim(
        0,
        max(max(values) * 1.25, 1),
    )

    ax.set_ylabel("Number assessed")

    ax.grid(axis="y")

    save_chart(
        fig,
        filename,
        title,
        "09_risk_distribution.csv",
    )

# ============================================================
# 10. PRIORITY RISK REGISTERS
# ============================================================

def chart_priority_register(
    source,
    id_column,
    score_column,
    title,
    filename,
):

    data = load_table(
        source
    ).sort_values(
        score_column,
        ascending=False,
    ).head(10)

    fig, ax = create_figure(
        title,
        "Highest-ranked entities by composite vulnerability score",
    )

    horizontal_bars(
        ax,
        data[id_column],
        data[score_column],
        [
            risk_color(value)
            for value in data[score_column]
        ],
        lambda value: f"{value:.2f}",
    )

    ax.set_xlim(0, 110)

    ax.axvline(
        50,
        linestyle="--",
        color=COLORS["orange"],
        alpha=0.7,
        label="High-risk threshold",
    )

    ax.set_xlabel("Risk score (0–100)")

    ax.legend(loc="lower right")

    save_chart(
        fig,
        filename,
        title,
        source,
    )

# ============================================================
# 11. INVENTORY VULNERABILITY
# ============================================================

def chart_inventory(findings):

    total = int(
        findings["enterprise"]["total_products"]
    )

    below = findings["risk"][
        "products_below_safety_stock"
    ]

    stockouts = findings["risk"][
        "products_stocked_out"
    ]

    values = [
        stockouts,
        below - stockouts,
        total - below,
    ]

    if min(values) < 0:
        raise ValueError(
            "Invalid inventory categories."
        )

    fig, ax = create_figure(
        "Inventory Vulnerability Assessment",
        "Mutually exclusive latest inventory categories",
    )

    horizontal_bars(
        ax,
        [
            "Stocked out",
            "Below safety stock, nonzero",
            "At or above safety stock",
        ],
        values,
        [
            COLORS["red"],
            COLORS["orange"],
            COLORS["green"],
        ],
        lambda value: (
            f"{value:.0f} "
            f"({value / total * 100:.1f}%)"
        ),
    )

    fig.subplots_adjust(left=0.29)

    ax.set_xlabel("Number of products")

    save_chart(
        fig,
        "10_inventory_vulnerability.png",
        "Inventory Vulnerability",
        "executive_findings.json",
    )

# ============================================================
# 12. FINANCIAL EXPOSURE
# ============================================================

def chart_financial(findings):

    financial = findings["financial"]

    fig, ax = create_figure(
        "Procurement Financial Exposure",
        "Financial indicators are not additive or confirmed accounting losses",
    )

    horizontal_bars(
        ax,
        [
            "Disrupted shipment value",
            "Unreceived goods value",
            "Freight expenditure",
        ],
        [
            financial[
                "disrupted_shipment_value_usd"
            ],
            financial[
                "unreceived_goods_value_usd"
            ],
            financial[
                "total_freight_cost_usd"
            ],
        ],
        [
            COLORS["orange"],
            COLORS["red"],
            COLORS["teal"],
        ],
        money,
    )

    fig.subplots_adjust(left=0.27)

    ax.xaxis.set_major_formatter(
        FuncFormatter(
            lambda value, position:
                f"${value / 1e6:.0f}M"
        )
    )

    save_chart(
        fig,
        "11_financial_exposure.png",
        "Financial Exposure",
        "21_financial_exposure.csv",
    )

# ============================================================
# 13. SCENARIO COMPARISON CHARTS
# ============================================================

def chart_scenario_comparison(
    baseline_column,
    mitigated_column,
    title,
    subtitle,
    filename,
    formatter,
    axis_label,
):

    data = load_table(
        "15_economic_strategy_analysis.csv"
    ).sort_values(
        baseline_column,
        ascending=False,
    )

    fig, ax = create_figure(
        title,
        subtitle,
        figsize=(14, 8),
    )

    positions = np.arange(len(data))

    height = 0.33

    baseline = data[
        baseline_column
    ].to_numpy()

    mitigated = data[
        mitigated_column
    ].to_numpy()

    ax.barh(
        positions - height / 2,
        baseline,
        height=height,
        color=COLORS["gray"],
        label="No mitigation",
    )

    ax.barh(
        positions + height / 2,
        mitigated,
        height=height,
        color=COLORS["teal"],
        label="Lowest-economic-impact strategy",
    )

    ax.set_yticks(
        positions,
        data["scenario_name"],
    )

    ax.invert_yaxis()

    maximum = max(
        baseline.max(),
        mitigated.max(),
        1,
    )

    ax.set_xlim(
        0,
        maximum * 1.30,
    )

    for index in range(len(data)):

        for value, offset in [
            (baseline[index], -height / 2),
            (mitigated[index], height / 2),
        ]:

            ax.text(
                value + maximum * 0.012,
                positions[index] + offset,
                formatter(value),
                va="center",
                fontsize=9,
            )

    ax.set_xlabel(axis_label)

    ax.xaxis.set_major_formatter(
        FuncFormatter(
            lambda value, position:
                formatter(value)
        )
    )

    ax.grid(axis="x")

    ax.legend(loc="lower right")

    fig.subplots_adjust(left=0.25)

    save_chart(
        fig,
        filename,
        title,
        "15_economic_strategy_analysis.csv",
    )

# ============================================================
# 14. SCENARIO FULFILMENT
# ============================================================

def chart_scenario_fulfilment():

    data = load_table(
        "15_economic_strategy_analysis.csv"
    ).sort_values(
        "fulfilment_rate_pct"
    )

    fig, ax = create_figure(
        "Residual Supply Continuity",
        "Fulfilment under the lowest-economic-impact strategy",
    )

    horizontal_bars(
        ax,
        data["scenario_name"],
        data["fulfilment_rate_pct"],
        [
            COLORS["orange"]
            if value < 90
            else COLORS["teal"]
            for value in
            data["fulfilment_rate_pct"]
        ],
        percentage,
    )

    ax.set_xlim(0, 115)

    ax.set_xlabel("Scenario fulfilment rate (%)")

    fig.subplots_adjust(left=0.27)

    save_chart(
        fig,
        "14_scenario_fulfilment.png",
        "Scenario Fulfilment",
        "15_economic_strategy_analysis.csv",
    )

# ============================================================
# 15. PREDICTIVE MODEL PERFORMANCE
# ============================================================

def chart_model_performance():

    data = load_table(
        "16_predictive_model_performance.csv"
    )

    data = data[
        data["partition"]
        .astype(str)
        .str.lower()
        .eq("test")
    ]

    metrics = [
        "precision",
        "recall",
        "f1_score",
        "roc_auc",
        "pr_auc",
    ]

    labels = [
        "Precision",
        "Recall",
        "F1-score",
        "ROC-AUC",
        "Average precision",
    ]

    fig, ax = create_figure(
        "Held-Out Predictive Model Performance",
        "Comparative evaluation of disruption classification models",
    )

    positions = np.arange(len(metrics))

    width = 0.35

    palette = [
        COLORS["teal"],
        COLORS["navy"],
    ]

    for index, (_, row) in enumerate(
        data.iterrows()
    ):

        offset = (
            index - (len(data) - 1) / 2
        ) * width

        values = row[metrics].astype(
            float
        ).to_numpy()

        bars = ax.bar(
            positions + offset,
            values,
            width=width,
            color=palette[
                index % len(palette)
            ],
            label=row["model"],
        )

        ax.bar_label(
            bars,
            fmt="%.3f",
            padding=3,
            fontsize=9,
        )

    ax.set_xticks(
        positions,
        labels,
    )

    ax.set_ylim(0, 1.05)

    ax.set_ylabel("Metric value")

    ax.grid(axis="y")

    ax.legend(loc="upper right")

    save_chart(
        fig,
        "15_predictive_model_performance.png",
        "Predictive Model Performance",
        "16_predictive_model_performance.csv",
    )

# ============================================================
# 16. PREDICTIVE FEATURE IMPORTANCE
# ============================================================

def chart_feature_importance(findings):

    data = load_table(
        "17_predictive_feature_importance.csv"
    )

    champion = findings["predictive"][
        "champion_model"
    ]

    data = data[
        data["model"] == champion
    ].sort_values(
        "rank"
    ).head(10)

    if data.empty:
        raise ValueError(
            "Champion feature importance unavailable."
        )

    fig, ax = create_figure(
        "Predictive Feature Importance",
        f"{champion} | Permutation importance",
    )

    labels = (
        data["feature"]
        .str.replace("_", " ")
        .str.title()
    )

    values = data[
        "importance_mean"
    ].to_numpy()

    ax.barh(
        labels,
        values,
        xerr=data["importance_std"],
        color=[
            COLORS["teal"]
            if value >= 0
            else COLORS["orange"]
            for value in values
        ],
        alpha=0.9,
        capsize=3,
    )

    ax.invert_yaxis()

    ax.axvline(
        0,
        color=COLORS["gray"],
        linewidth=1,
    )

    ax.set_xlabel(
        "Mean permutation importance"
    )

    ax.grid(axis="x")

    fig.subplots_adjust(left=0.29)

    save_chart(
        fig,
        "16_predictive_feature_importance.png",
        "Predictive Feature Importance",
        "17_predictive_feature_importance.csv",
    )

# ============================================================
# 17. REVIEW CAPACITY
# ============================================================

def chart_review_capacity():

    data = load_table(
        "18_review_capacity.csv"
    ).sort_values(
        "review_capacity_pct"
    )

    fig, ax = create_figure(
        "Risk-Based Shipment Review Capacity",
        "Disruption capture and review precision across review budgets",
    )

    ax.plot(
        data["review_capacity_pct"],
        data["disruption_capture_rate_pct"],
        marker="o",
        linewidth=2.5,
        color=COLORS["teal"],
        label="Disruption capture rate",
    )

    ax.plot(
        data["review_capacity_pct"],
        data["review_precision_pct"],
        marker="s",
        linewidth=2.5,
        color=COLORS["orange"],
        label="Review precision",
    )

    ax.set_xlabel(
        "Shipment review capacity (%)"
    )

    ax.set_ylabel("Percentage")

    ax.set_ylim(0, 105)

    ax.grid()

    ax.legend(loc="best")

    save_chart(
        fig,
        "17_shipment_review_capacity.png",
        "Shipment Review Capacity",
        "18_review_capacity.csv",
    )

# ============================================================
# 18. RISK DIMENSION CONTRIBUTIONS
# ============================================================

def chart_risk_dimensions():

    data = load_table(
        "10_risk_dimension_analysis.csv"
    )

    data = data.sort_values(
        [
            "model",
            "average_weighted_contribution",
        ],
        ascending=[True, False],
    )

    labels = (
        data["model"].astype(str)
        + ": "
        + data["risk_dimension"].astype(str)
    ).str.replace(
        "_",
        " ",
    )

    fig, ax = create_figure(
        "Risk Dimension Contributions",
        "Average weighted contributions to composite vulnerability scores",
        figsize=(14, 9),
    )

    horizontal_bars(
        ax,
        labels,
        data["average_weighted_contribution"],
        [
            COLORS["teal"]
            if "supplier" in str(model).lower()
            else COLORS["navy"]
            for model in data["model"]
        ],
        lambda value: f"{value:.2f}",
    )

    fig.subplots_adjust(left=0.33)

    ax.set_xlabel(
        "Average weighted contribution"
    )

    save_chart(
        fig,
        "18_risk_dimension_contributions.png",
        "Risk Dimension Contributions",
        "10_risk_dimension_analysis.csv",
    )

# ============================================================
# 19. GENERATE ALL CHARTS
# ============================================================

def generate_charts():

    summary = load_evidence(
        "evidence_summary.json"
    )

    if not summary.get(
        "technical_validation_passed",
        False,
    ):
        raise RuntimeError(
            "Stage 09F.2 validation has not passed."
        )

    findings = load_evidence(
        "executive_findings.json"
    )

    # Verify that the original analytical sources
    # still match the extraction manifest.

    manifest_path = (
        EVIDENCE_DIR / "source_manifest.csv"
    )

    register_source(manifest_path)

    manifest = pd.read_csv(
        manifest_path
    )

    for _, row in manifest.iterrows():

        path = ROOT / row["relative_path"]

        register_source(path)

        if SOURCE_HASHES[path] != row["sha256"]:

            raise RuntimeError(
                f"Source changed after evidence "
                f"extraction: {path.name}"
            )

    check(
        "Original analytical source fingerprints",
        True,
        f"{len(manifest)} sources verified",
    )

    chart_enterprise_risk(findings)

    chart_operational_performance(findings)

    chart_monthly_disruption()

    chart_geographic_exposure()

    chart_geographic_matrix()

    chart_risk_distribution(
        "supplier_count",
        "Supplier Risk Distribution",
        "06_supplier_risk_distribution.png",
    )

    chart_risk_distribution(
        "product_count",
        "Product Risk Distribution",
        "07_product_risk_distribution.png",
    )

    chart_priority_register(
        "05_supplier_risk_register.csv",
        "supplier_id",
        "supplier_risk_score",
        "Top Ten Supplier Vulnerabilities",
        "08_priority_suppliers.png",
    )

    chart_priority_register(
        "06_product_risk_register.csv",
        "product_id",
        "product_risk_score",
        "Top Ten Product Vulnerabilities",
        "09_priority_products.png",
    )

    chart_inventory(findings)

    chart_financial(findings)

    chart_scenario_comparison(
        "baseline_impact_usd",
        "total_economic_impact_usd",
        "Scenario Economic Impact",
        "Baseline versus lowest-economic-impact mitigation",
        "12_scenario_economic_impact.png",
        money,
        "Simulated economic impact (USD)",
    )

    chart_scenario_comparison(
        "baseline_shortage_units",
        "final_shortage_units",
        "Mitigation Shortage Reduction",
        "Baseline versus mitigated shortage quantities",
        "13_mitigation_shortage_reduction.png",
        integer,
        "Shortage units",
    )

    chart_scenario_fulfilment()

    chart_model_performance()

    chart_feature_importance(findings)

    chart_review_capacity()

    chart_risk_dimensions()

# ============================================================
# 20. FINAL VALIDATION
# ============================================================

def validate_outputs():

    check(
        "Required chart count",
        len(CHARTS) == EXPECTED_CHARTS,
        f"{len(CHARTS)} / {EXPECTED_CHARTS}",
    )

    hashes = [
        item["sha256"]
        for item in CHARTS
    ]

    check(
        "Chart file uniqueness",
        len(hashes) == len(set(hashes)),
    )

    for path, original_hash in (
        SOURCE_HASHES.items()
    ):

        check(
            f"Source unchanged: {path.name}",
            path.is_file()
            and sha256(path) == original_hash,
        )

# ============================================================
# 21. PUBLICATION AND ARCHIVING
# ============================================================

def publish():

    validation = pd.DataFrame(CHECKS)

    validation.to_csv(
        ARCHIVE / "chart_validation.csv",
        index=False,
    )

    inventory = pd.DataFrame(CHARTS)

    inventory.to_csv(
        ARCHIVE / "chart_inventory.csv",
        index=False,
    )

    failures = validation[
        validation["status"] == "FAIL"
    ]

    failures.to_csv(
        ARCHIVE / "failed_controls.csv",
        index=False,
    )

    passed = int(
        validation["status"].eq("PASS").sum()
    )

    failed = len(failures)

    success = (
        failed == 0
        and len(CHARTS) == EXPECTED_CHARTS
    )

    if success:

        CHART_DIR.mkdir(
            parents=True,
            exist_ok=True,
        )

        for chart in CHARTS:

            filename = chart["filename"]

            shutil.copy2(
                STAGING / filename,
                CHART_DIR / filename,
            )

        shutil.copy2(
            ARCHIVE / "chart_inventory.csv",
            EVIDENCE_DIR / "chart_inventory.csv",
        )

        shutil.copy2(
            ARCHIVE / "chart_validation.csv",
            EVIDENCE_DIR / "chart_validation.csv",
        )

    summary = {
        "project":
            "CHENQO PharmaRisk Intelligence",
        "stage": "09F.4",
        "run_id": RUN_ID,
        "classification":
            "Synthetic demonstration data",
        "required_charts": EXPECTED_CHARTS,
        "generated_charts": len(CHARTS),
        "published_charts":
            len(CHARTS) if success else 0,
        "controls_assessed": len(validation),
        "controls_passed": passed,
        "controls_failed": failed,
        "technical_validation_passed": success,
        "manual_visual_review_completed": False,
        "requested_dpi": DPI,
        "archive": str(ARCHIVE),
    }

    summary_path = (
        ARCHIVE / "chart_summary.json"
    )

    with summary_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            summary,
            file,
            indent=4,
        )

    if success:

        shutil.copy2(
            summary_path,
            EVIDENCE_DIR / "chart_summary.json",
        )

    print("\n" + "=" * 70)

    print("EXECUTIVE CHART GENERATION COMPLETION")

    print("=" * 70)

    print(
        f"Required charts      : "
        f"{EXPECTED_CHARTS}"
    )

    print(
        f"Generated charts     : "
        f"{len(CHARTS)}"
    )

    print(
        f"Published charts     : "
        f"{len(CHARTS) if success else 0}"
    )

    print(
        f"Controls assessed    : "
        f"{len(validation)}"
    )

    print(
        f"Controls passed      : {passed}"
    )

    print(
        f"Controls failed      : {failed}"
    )

    print(
        f"Technical status     : "
        f"{'PASS' if success else 'FAIL'}"
    )

    print("Manual visual review : Pending")

    print(f"Archive              : {ARCHIVE}")

    print("=" * 70)

    return 0 if success else 1

# ============================================================
# 22. MAIN EXECUTION
# ============================================================

def main():

    print("=" * 70)

    print("CHENQO PHARMARISK INTELLIGENCE")

    print(
        "STAGE 09F.4: EXECUTIVE CHART GENERATION"
    )

    print("=" * 70)

    try:

        generate_charts()

    except Exception as error:

        check(
            "Chart generation execution",
            False,
            f"{type(error).__name__}: {error}",
        )

    finally:

        plt.close("all")

    validate_outputs()

    return publish()

if __name__ == "__main__":

    raise SystemExit(main())