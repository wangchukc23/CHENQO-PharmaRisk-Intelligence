
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Executive Command Center
Version: 1.0
Turning Data into Tomorrow
============================================================
"""

import pandas as pd
import streamlit as st
import plotly.express as px

from dashboards.common import (
    COLORS,
    RISK_COLORS,
    RISK_ORDER,
    read_csv,
    query,
    money,
    number,
    percentage,
    header,
    section,
    show_chart,
    risk_gauge,
    download_table,
    display_table,
)


# ==========================================================
# 1. ANALYTICAL DATA LOADING
# ==========================================================

def load_data():

    kpi = query(
        "SELECT * FROM vw_executive_kpis"
    ).iloc[0]

    monthly = query(
        """
        SELECT *
        FROM vw_monthly_shipments
        ORDER BY month
        """
    )

    monthly["month"] = pd.to_datetime(
        monthly["month"]
    )

    suppliers = read_csv(
        "supplier_risk_assessment.csv"
    )

    products = read_csv(
        "product_risk_assessment.csv"
    )

    distribution = read_csv(
        "risk_distribution.csv"
    )

    dimensions = read_csv(
        "risk_dimension_analysis.csv"
    )

    inventory = query(
        "SELECT * FROM vw_latest_inventory"
    )

    shortages = query(
        """
        SELECT *
        FROM vw_monthly_shortages
        ORDER BY month
        """
    )

    shortages["month"] = pd.to_datetime(
        shortages["month"]
    )

    return (
        kpi,
        monthly,
        suppliers,
        products,
        distribution,
        dimensions,
        inventory,
        shortages,
    )


# ==========================================================
# 2. ENTERPRISE VULNERABILITY CALCULATION
# ==========================================================

def calculate_enterprise_risk(products):

    weights = products[
        "monthly_demand_value_usd"
    ]

    scores = products[
        "product_risk_score"
    ]

    total_weight = weights.sum()

    if total_weight <= 0:

        raise ValueError(
            "Total demand-value weight must be positive."
        )

    score = (
        (scores * weights).sum()
        / total_weight
    )

    return float(score)


def classify_risk(score):

    if score < 25:
        return "Low"

    if score < 50:
        return "Moderate"

    if score < 75:
        return "High"

    return "Critical"


# ==========================================================
# 3. EXECUTIVE KPI CARDS
# ==========================================================

def render_kpis(kpi):

    section("Enterprise Performance")

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Shipment Value",
        money(kpi["total_shipment_value_usd"]),
    )

    b.metric(
        "Total Suppliers",
        number(kpi["total_suppliers"]),
    )

    c.metric(
        "Total Products",
        number(kpi["total_products"]),
    )

    d.metric(
        "Supplier Countries",
        number(kpi["supplier_countries"]),
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Shipment Disruption Rate",
        percentage(kpi["disruption_rate_pct"]),
    )

    b.metric(
        "On-Time Delivery",
        percentage(kpi["on_time_delivery_pct"]),
    )

    c.metric(
        "Shipment Fill Rate",
        percentage(kpi["shipment_fill_rate_pct"]),
    )

    d.metric(
        "Average Delay",
        f"{kpi['average_delay_days']:.2f} days",
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Shipments",
        number(kpi["total_shipments"]),
    )

    b.metric(
        "Disrupted Shipments",
        number(kpi["disrupted_shipments"]),
    )

    c.metric(
        "Total Freight Cost",
        money(kpi["total_freight_cost_usd"]),
    )

    d.metric(
        "Inventory Shortage Units",
        number(kpi["total_shortage_units"]),
    )


# ==========================================================
# 4. ENTERPRISE VULNERABILITY
# ==========================================================

def render_vulnerability(
    suppliers,
    products,
    inventory,
):

    section("Enterprise Vulnerability Intelligence")

    score = calculate_enterprise_risk(
        products
    )

    risk_level = classify_risk(score)

    high_suppliers = int(
        suppliers["supplier_risk_level"]
        .isin(["High", "Critical"])
        .sum()
    )

    high_products = int(
        products["product_risk_level"]
        .isin(["High", "Critical"])
        .sum()
    )

    below_safety = int(
        (
            inventory["days_of_inventory"]
            < inventory["safety_stock_days"]
        ).sum()
    )

    stockouts = int(
        (
            inventory["closing_stock_units"] <= 0
        ).sum()
    )

    left, right = st.columns([1, 1.3])

    with left:

        show_chart(
            risk_gauge(score),
            height=340,
            key="executive_risk_gauge",
        )

        st.markdown(
            f"**Enterprise risk classification:** "
            f"{risk_level}"
        )

        st.caption(
            "Pharmaceutical Supply Chain "
            "Vulnerability Index (PSCVI). "
            "Demand-value-weighted composite score."
        )

    with right:

        a, b = st.columns(2)

        a.metric(
            "High / Critical Suppliers",
            number(high_suppliers),
        )

        b.metric(
            "High / Critical Products",
            number(high_products),
        )

        a, b = st.columns(2)

        a.metric(
            "Below Safety Stock",
            number(below_safety),
        )

        b.metric(
            "Stocked-Out Products",
            number(stockouts),
        )

        st.caption(
            "Inventory indicators reflect the latest "
            "available monthly inventory records. "
            "Stockouts are included in the below-safety-"
            "stock count where applicable."
        )

    if risk_level in ["High", "Critical"]:

        st.error(
            "Elevated enterprise vulnerability. "
            "Prioritize risk mitigation and "
            "supply continuity assessment."
        )

    elif risk_level == "Moderate":

        st.warning(
            "Moderate enterprise vulnerability. "
            "Targeted supplier and inventory "
            "interventions should be evaluated."
        )

    else:

        st.success(
            "Low composite vulnerability. "
            "Continue monitoring individual "
            "high-risk exposures."
        )

    return {
        "enterprise_score": score,
        "enterprise_level": risk_level,
        "high_suppliers": high_suppliers,
        "high_products": high_products,
        "below_safety": below_safety,
        "stockouts": stockouts,
    }


# ==========================================================
# 5. MONTHLY SHIPMENT PERFORMANCE
# ==========================================================

def render_monthly_performance(monthly):

    section("Shipment Performance Intelligence")

    available_years = sorted(
        monthly["month"].dt.year.unique()
    )

    selected_years = st.multiselect(
        "Shipment reporting years",
        options=available_years,
        default=available_years,
        key="executive_shipment_years",
    )

    filtered = monthly[
        monthly["month"].dt.year.isin(
            selected_years
        )
    ].copy()

    if filtered.empty:

        st.info(
            "Select at least one reporting year."
        )

        return

    left, right = st.columns(2)

    with left:

        fig = px.line(
            filtered,
            x="month",
            y="shipment_value_usd",
            markers=True,
            title="Monthly Shipment Value",
            labels={
                "month": "Reporting Month",
                "shipment_value_usd":
                    "Shipment Value (USD)",
            },
            color_discrete_sequence=[
                COLORS["teal"]
            ],
        )

        fig.update_yaxes(
            tickprefix="$",
            tickformat="~s",
        )

        fig.update_traces(
            line_width=3,
            hovertemplate=(
                "%{x|%b %Y}<br>"
                "$%{y:,.2f}<extra></extra>"
            ),
        )

        show_chart(
            fig,
            height=350,
            key="executive_shipment_value",
        )

    with right:

        fig = px.line(
            filtered,
            x="month",
            y="disruption_rate_pct",
            markers=True,
            title="Monthly Disruption Rate",
            labels={
                "month": "Reporting Month",
                "disruption_rate_pct":
                    "Disruption Rate (%)",
            },
            color_discrete_sequence=[
                COLORS["orange"]
            ],
        )

        fig.update_yaxes(
            ticksuffix="%",
            rangemode="tozero",
        )

        fig.update_traces(
            line_width=3
        )

        show_chart(
            fig,
            height=350,
            key="executive_disruption_rate",
        )

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            filtered,
            x="month",
            y=[
                "shipment_count",
                "disrupted_shipments",
            ],
            barmode="group",
            title="Monthly Shipment Activity",
            labels={
                "month": "Reporting Month",
                "value": "Shipments",
                "variable": "Indicator",
            },
            color_discrete_sequence=[
                COLORS["teal"],
                COLORS["orange"],
            ],
        )

        fig.for_each_trace(
            lambda trace: trace.update(
                name={
                    "shipment_count":
                        "Total Shipments",
                    "disrupted_shipments":
                        "Disrupted Shipments",
                }.get(trace.name, trace.name)
            )
        )

        show_chart(
            fig,
            height=350,
            key="executive_shipment_activity",
        )

    with right:

        fig = px.bar(
            filtered,
            x="month",
            y="average_delay_days",
            title="Average Monthly Delivery Delay",
            labels={
                "month": "Reporting Month",
                "average_delay_days":
                    "Average Delay (Days)",
            },
            color_discrete_sequence=[
                COLORS["navy"]
            ],
        )

        show_chart(
            fig,
            height=350,
            key="executive_monthly_delay",
        )

    download_table(
        filtered,
        "executive_monthly_performance.csv",
        "download_executive_monthly",
    )


# ==========================================================
# 6. RISK DISTRIBUTION AND CONTRIBUTION
# ==========================================================

def render_risk_analysis(
    distribution,
    dimensions,
):

    section("Risk Distribution and Drivers")

    left, right = st.columns(2)

    with left:

        risk_data = distribution.melt(
            id_vars="risk_level",
            value_vars=[
                "supplier_count",
                "product_count",
            ],
            var_name="entity_type",
            value_name="count",
        )

        risk_data["entity_type"] = (
            risk_data["entity_type"].map({
                "supplier_count": "Suppliers",
                "product_count": "Products",
            })
        )

        fig = px.bar(
            risk_data,
            x="risk_level",
            y="count",
            color="entity_type",
            barmode="group",
            title="Supplier and Product Risk",
            category_orders={
                "risk_level": RISK_ORDER
            },
            labels={
                "risk_level": "Risk Classification",
                "count": "Entity Count",
                "entity_type": "Entity",
            },
            color_discrete_sequence=[
                COLORS["navy"],
                COLORS["teal"],
            ],
        )

        show_chart(
            fig,
            height=390,
            key="executive_risk_distribution",
        )

    with right:

        models = (
            dimensions["model"]
            .dropna()
            .unique()
            .tolist()
        )

        selected_model = st.selectbox(
            "Risk assessment model",
            options=models,
            key="executive_risk_model",
        )

        selected = dimensions[
            dimensions["model"] == selected_model
        ].copy()

        selected = selected.sort_values(
            "average_weighted_contribution"
        )

        selected["risk_dimension"] = (
            selected["risk_dimension"]
            .astype(str)
            .str.replace("_", " ", regex=False)
            .str.title()
        )

        fig = px.bar(
            selected,
            x="average_weighted_contribution",
            y="risk_dimension",
            orientation="h",
            title="Weighted Risk Contributions",
            labels={
                "average_weighted_contribution":
                    "Average Contribution (Points)",
                "risk_dimension": "Risk Dimension",
            },
            color_discrete_sequence=[
                COLORS["teal"]
            ],
        )

        show_chart(
            fig,
            height=390,
            key="executive_risk_contributions",
        )

    st.caption(
        "Risk classifications and contributions "
        "are based on the project's illustrative "
        "composite scoring methodology. "
        "They are not calibrated probabilities "
        "of disruption."
    )


# ==========================================================
# 7. INVENTORY INTELLIGENCE
# ==========================================================

def render_inventory(
    inventory,
    shortages,
):

    section("Inventory Vulnerability Intelligence")

    left, right = st.columns(2)

    with left:

        status = (
            inventory["inventory_status"]
            .value_counts()
            .rename_axis("inventory_status")
            .reset_index(name="product_count")
        )

        fig = px.pie(
            status,
            names="inventory_status",
            values="product_count",
            hole=0.65,
            title="Latest Inventory Status",
            color="inventory_status",
            color_discrete_map={
                "Adequate": COLORS["green"],
                "Below Safety Stock":
                    COLORS["orange"],
                "Stockout": COLORS["red"],
            },
        )

        fig.update_traces(
            textinfo="label+value"
        )

        show_chart(
            fig,
            height=380,
            key="executive_inventory_status",
        )

    with right:

        fig = px.bar(
            shortages,
            x="month",
            y="shortage_units",
            title="Monthly Inventory Shortages",
            labels={
                "month": "Reporting Month",
                "shortage_units":
                    "Inventory Shortage Units",
            },
            color_discrete_sequence=[
                COLORS["orange"]
            ],
        )

        show_chart(
            fig,
            height=380,
            key="executive_inventory_shortages",
        )

    st.caption(
        "The synthetic inventory dataset is modeled "
        "separately from shipment receipts. "
        "These charts should not be interpreted "
        "as a reconciled physical inventory ledger."
    )


# ==========================================================
# 8. PRIORITY PRODUCT RISK REGISTER
# ==========================================================

def render_priority_products(products):

    section("Priority Product Risk Register")

    a, b, c = st.columns(3)

    categories = sorted(
        products["therapeutic_category"]
        .unique()
    )

    criticalities = sorted(
        products["criticality"]
        .unique()
    )

    selected_categories = a.multiselect(
        "Therapeutic category",
        options=categories,
        default=[],
        key="executive_product_categories",
    )

    selected_criticalities = b.multiselect(
        "Product criticality",
        options=criticalities,
        default=[],
        key="executive_product_criticality",
    )

    selected_risks = c.multiselect(
        "Risk classification",
        options=RISK_ORDER,
        default=[],
        key="executive_product_risk",
    )

    filtered = products.copy()

    if selected_categories:

        filtered = filtered[
            filtered["therapeutic_category"]
            .isin(selected_categories)
        ]

    if selected_criticalities:

        filtered = filtered[
            filtered["criticality"]
            .isin(selected_criticalities)
        ]

    if selected_risks:

        filtered = filtered[
            filtered["product_risk_level"]
            .isin(selected_risks)
        ]

    filtered = filtered.sort_values(
        "product_risk_score",
        ascending=False,
    )

    if filtered.empty:

        st.info(
            "No products match the selected filters."
        )

        return

    top = filtered.head(10).sort_values(
        "product_risk_score"
    )

    fig = px.bar(
        top,
        x="product_risk_score",
        y="product_name",
        color="product_risk_level",
        orientation="h",
        title="Top 10 Products by Vulnerability",
        color_discrete_map=RISK_COLORS,
        labels={
            "product_risk_score":
                "Product Risk Score",
            "product_name": "Product",
            "product_risk_level":
                "Risk Classification",
        },
        hover_data=[
            "criticality",
            "primary_risk_driver",
            "days_of_inventory",
        ],
    )

    fig.update_xaxes(
        range=[0, 100]
    )

    show_chart(
        fig,
        height=480,
        key="executive_priority_products",
    )

    columns = [
        "product_id",
        "product_name",
        "therapeutic_category",
        "criticality",
        "product_risk_score",
        "product_risk_level",
        "days_of_inventory",
        "inventory_status",
        "primary_risk_driver",
        "recommended_action",
    ]

    register = filtered[columns].copy()

    register.columns = [
        "Product ID",
        "Product",
        "Therapeutic Category",
        "Criticality",
        "Risk Score",
        "Risk Level",
        "Days of Inventory",
        "Inventory Status",
        "Primary Risk Driver",
        "Recommended Action",
    ]

    st.caption(
        f"Displaying {len(register):,} "
        "products matching the selected filters."
    )

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Risk Score":
                st.column_config.ProgressColumn(
                    "Risk Score",
                    min_value=0,
                    max_value=100,
                    format="%.2f",
                ),
            "Days of Inventory":
                st.column_config.NumberColumn(
                    "Days of Inventory",
                    format="%.1f",
                ),
        },
    )

    download_table(
        register,
        "executive_priority_product_register.csv",
        "download_executive_products",
    )


# ==========================================================
# 9. EXECUTIVE MANAGEMENT RECOMMENDATIONS
# ==========================================================

def render_recommendations(
    kpi,
    suppliers,
    products,
    indicators,
):

    section("Executive Management Recommendations")

    highest_product = products.sort_values(
        "product_risk_score",
        ascending=False,
    ).iloc[0]

    highest_supplier = suppliers.sort_values(
        "supplier_risk_score",
        ascending=False,
    ).iloc[0]

    recommendations = [

        {
            "Priority": "1 — Immediate",
            "Business Area": "Inventory Management",
            "Evidence": (
                f"{indicators['stockouts']} products "
                "have zero closing stock."
            ),
            "Recommended Action": (
                "Review stockout exposure, "
                "prioritize critical medicines "
                "and evaluate replenishment options."
            ),
            "Responsible Function":
                "Inventory and Procurement",
        },

        {
            "Priority": "2 — High",
            "Business Area": "Supplier Management",
            "Evidence": (
                f"{indicators['high_suppliers']} "
                "suppliers are classified as "
                "High or Critical risk."
            ),
            "Recommended Action": (
                "Conduct targeted supplier reviews "
                "and evaluate qualified alternative "
                "sources where feasible."
            ),
            "Responsible Function":
                "Strategic Procurement",
        },

        {
            "Priority": "3 — High",
            "Business Area": "Product Continuity",
            "Evidence": (
                f"{highest_product['product_id']} "
                "has the highest product risk score "
                f"({highest_product['product_risk_score']:.2f})."
            ),
            "Recommended Action": (
                "Review the product's primary risk "
                "driver and evaluate a product-specific "
                "continuity plan."
            ),
            "Responsible Function":
                "Supply Chain Planning",
        },

        {
            "Priority": "4 — High",
            "Business Area": "Logistics Performance",
            "Evidence": (
                "Observed on-time delivery is "
                f"{kpi['on_time_delivery_pct']:.2f}%."
            ),
            "Recommended Action": (
                "Investigate delivery delays, "
                "review carrier performance and "
                "evaluate lead-time assumptions."
            ),
            "Responsible Function":
                "Logistics Management",
        },

        {
            "Priority": "5 — Targeted",
            "Business Area": "Supplier Vulnerability",
            "Evidence": (
                f"{highest_supplier['supplier_id']} "
                "has the highest supplier risk score "
                f"({highest_supplier['supplier_risk_score']:.2f})."
            ),
            "Recommended Action": (
                "Assess the supplier's risk drivers, "
                "contractual exposure and feasible "
                "risk reduction measures."
            ),
            "Responsible Function":
                "Supplier Risk Management",
        },
    ]

    recommendations = pd.DataFrame(
        recommendations
    )

    display_table(recommendations)

    download_table(
        recommendations,
        "executive_management_recommendations.csv",
        "download_executive_recommendations",
    )

    st.caption(
        "Recommendations are illustrative management "
        "review priorities derived from synthetic data. "
        "They require human assessment before any "
        "real-world implementation."
    )


# ==========================================================
# 10. ANALYTICAL VALIDATION SUMMARY
# ==========================================================

def render_validation():

    section("Analytical System Readiness")

    files = {
        "Dataset Generation":
            "data_validation_report.csv",

        "Analytical Database":
            "database_validation.csv",

        "Risk Assessment":
            "risk_validation_report.csv",

        "Disruption Simulation":
            "simulation_validation_report.csv",

        "Predictive Analytics":
            "ml_validation_report.csv",
    }

    records = []

    for component, filename in files.items():

        report = read_csv(filename)

        statuses = (
            report["status"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        total = len(report)

        passed = int(
            (statuses == "PASS").sum()
        )

        failed = int(
            (statuses == "FAIL").sum()
        )

        records.append({
            "Component": component,
            "Controls": total,
            "Passed": passed,
            "Failed": failed,
            "Other": total - passed - failed,
            "Status": (
                "PASS"
                if total > 0 and passed == total
                else "REVIEW"
            ),
        })

    validation = pd.DataFrame(records)

    total = int(
        validation["Controls"].sum()
    )

    passed = int(
        validation["Passed"].sum()
    )

    failed = int(
        validation["Failed"].sum()
    )

    pass_rate = (
        passed / total * 100
        if total > 0
        else 0
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Validation Controls",
        number(total),
    )

    b.metric(
        "Controls Passed",
        number(passed),
    )

    c.metric(
        "Controls Failed",
        number(failed),
    )

    d.metric(
        "Validation Pass Rate",
        percentage(pass_rate),
    )

    display_table(validation)

    if total > 0 and total == passed:

        st.success(
            "All recorded backend analytical "
            "validation controls have passed."
        )

    else:

        st.warning(
            "Some analytical controls "
            "require further review."
        )

    st.caption(
        "These controls validate the recorded "
        "backend analytical processes. They do not "
        "establish real-world predictive validity "
        "or complete application acceptance testing."
    )


# ==========================================================
# 11. MAIN EXECUTIVE DASHBOARD
# ==========================================================

def render():

    header(
        "Executive Command Center",
        "Enterprise pharmaceutical supply chain "
        "performance, vulnerability and resilience.",
    )

    (
        kpi,
        monthly,
        suppliers,
        products,
        distribution,
        dimensions,
        inventory,
        shortages,
    ) = load_data()

    render_kpis(kpi)

    indicators = render_vulnerability(
        suppliers,
        products,
        inventory,
    )

    render_monthly_performance(monthly)

    render_risk_analysis(
        distribution,
        dimensions,
    )

    render_inventory(
        inventory,
        shortages,
    )

    render_priority_products(products)

    render_recommendations(
        kpi,
        suppliers,
        products,
        indicators,
    )

    render_validation()

    st.info(
        "CHENQO PharmaRisk Intelligence is a "
        "synthetic-data research and portfolio "
        "prototype. It is not intended for "
        "production procurement, clinical decisions "
        "or operational forecasting."
    )


# ==========================================================
# END OF MODULE
# ==========================================================
