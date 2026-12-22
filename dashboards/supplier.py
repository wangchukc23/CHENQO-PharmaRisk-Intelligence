
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Supplier & Product Intelligence
Version: 1.0
Turning Data into Tomorrow
============================================================
"""

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from dashboards.common import (
    COLORS,
    RISK_COLORS,
    RISK_ORDER,
    read_csv,
    money,
    number,
    percentage,
    header,
    section,
    show_chart,
    download_table,
    display_table,
)


# ==========================================================
# 1. DATA LOADING
# ==========================================================

def load_data():

    suppliers = read_csv(
        "supplier_risk_assessment.csv"
    )

    products = read_csv(
        "product_risk_assessment.csv"
    )

    return suppliers, products


# ==========================================================
# 2. SHARED RADAR CHART
# ==========================================================

def create_radar(
    labels,
    values,
    title,
):

    labels = list(labels)
    values = [float(v) for v in values]

    fig = go.Figure()

    fig.add_trace(
        go.Scatterpolar(
            r=values + [values[0]],
            theta=labels + [labels[0]],
            fill="toself",
            fillcolor="rgba(22,139,145,0.20)",
            line={
                "color": COLORS["teal"],
                "width": 3,
            },
            name="Risk Score",
            hovertemplate=(
                "%{theta}: %{r:.2f}"
                "<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        title=title,
        showlegend=False,
        polar={
            "radialaxis": {
                "visible": True,
                "range": [0, 100],
                "tickvals": [
                    0, 25, 50, 75, 100
                ],
                "gridcolor": "#CBD5E1",
            },
            "angularaxis": {
                "gridcolor": "#CBD5E1",
            },
            "bgcolor": "#F8FAFC",
        },
    )

    return fig


# ==========================================================
# 3. SUPPLIER FILTERS
# ==========================================================

def filter_suppliers(data):

    section("Supplier Intelligence Filters")

    a, b, c = st.columns(3)

    countries = a.multiselect(
        "Supplier country",
        options=sorted(
            data["country_name"].unique()
        ),
        key="supplier_country_filter",
    )

    supplier_types = b.multiselect(
        "Supplier type",
        options=sorted(
            data["supplier_type"].unique()
        ),
        key="supplier_type_filter",
    )

    risk_levels = c.multiselect(
        "Supplier risk classification",
        options=RISK_ORDER,
        key="supplier_risk_filter",
    )

    filtered = data.copy()

    if countries:

        filtered = filtered[
            filtered["country_name"]
            .isin(countries)
        ]

    if supplier_types:

        filtered = filtered[
            filtered["supplier_type"]
            .isin(supplier_types)
        ]

    if risk_levels:

        filtered = filtered[
            filtered["supplier_risk_level"]
            .isin(risk_levels)
        ]

    st.caption(
        "All supplier indicators below reflect "
        "the selected filters. Leave filters "
        "empty to include all suppliers."
    )

    return filtered


# ==========================================================
# 4. SUPPLIER PERFORMANCE KPIs
# ==========================================================

def render_supplier_kpis(data):

    section("Supplier Performance Overview")

    high_risk = data[
        "supplier_risk_level"
    ].isin(
        ["High", "Critical"]
    ).sum()

    a, b, c, d = st.columns(4)

    a.metric(
        "Suppliers Assessed",
        number(len(data)),
    )

    b.metric(
        "Average Supplier Risk",
        f"{data['supplier_risk_score'].mean():.2f}",
    )

    c.metric(
        "High / Critical Suppliers",
        number(high_risk),
    )

    d.metric(
        "Supplier Shipment Value",
        money(
            data["shipment_value_usd"].sum()
        ),
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Average Observed On-Time Rate",
        percentage(
            data["observed_on_time_pct"].mean()
        ),
    )

    b.metric(
        "Average Quality Acceptance",
        percentage(
            data["quality_acceptance_rate"].mean()
            * 100
        ),
    )

    c.metric(
        "Average Compliance Score",
        f"{data['compliance_score'].mean():.2f}",
    )

    d.metric(
        "Average Financial Stability",
        f"{data['financial_stability_score'].mean():.2f}",
    )

    st.caption(
        "Supplier averages are unweighted "
        "across the selected suppliers."
    )


# ==========================================================
# 5. SUPPLIER RISK RANKING
# ==========================================================

def render_supplier_ranking(data):

    section("Supplier Vulnerability Ranking")

    top_n = st.select_slider(
        "Number of suppliers to display",
        options=[5, 10, 15, 20, 30],
        value=15,
        key="supplier_top_n",
    )

    ranked = data.nlargest(
        top_n,
        "supplier_risk_score",
    ).sort_values(
        "supplier_risk_score"
    )

    fig = px.bar(
        ranked,
        x="supplier_risk_score",
        y="supplier_id",
        color="supplier_risk_level",
        orientation="h",
        color_discrete_map=RISK_COLORS,
        title="Highest Vulnerability Suppliers",
        labels={
            "supplier_risk_score":
                "Supplier Risk Score",
            "supplier_id": "Supplier",
            "supplier_risk_level":
                "Risk Classification",
        },
        hover_data=[
            "supplier_name",
            "country_name",
            "primary_risk_driver",
            "shipment_value_usd",
        ],
    )

    fig.update_xaxes(
        range=[0, 100]
    )

    show_chart(
        fig,
        height=max(420, len(ranked) * 27 + 100),
        key="supplier_risk_ranking",
    )


# ==========================================================
# 6. SUPPLIER PERFORMANCE ANALYSIS
# ==========================================================

def render_supplier_performance(data):

    section("Supplier Operational Intelligence")

    left, right = st.columns(2)

    with left:

        fig = px.scatter(
            data,
            x="observed_on_time_pct",
            y="quality_acceptance_rate",
            size="shipment_value_usd",
            color="supplier_risk_level",
            hover_name="supplier_name",
            color_discrete_map=RISK_COLORS,
            title="Delivery and Quality Performance",
            labels={
                "observed_on_time_pct":
                    "Observed On-Time Delivery (%)",
                "quality_acceptance_rate":
                    "Quality Acceptance Rate",
                "supplier_risk_level":
                    "Risk Classification",
            },
            hover_data=[
                "supplier_id",
                "country_name",
                "supplier_risk_score",
            ],
        )

        fig.update_yaxes(
            tickformat=".0%"
        )

        fig.update_xaxes(
            range=[0, 100],
            ticksuffix="%",
        )

        show_chart(
            fig,
            height=420,
            key="supplier_delivery_quality",
        )

    with right:

        fig = px.scatter(
            data,
            x="financial_stability_score",
            y="compliance_score",
            size="shipment_value_usd",
            color="supplier_risk_level",
            hover_name="supplier_name",
            color_discrete_map=RISK_COLORS,
            title="Financial Stability and Compliance",
            labels={
                "financial_stability_score":
                    "Financial Stability Score",
                "compliance_score":
                    "Compliance Score",
                "supplier_risk_level":
                    "Risk Classification",
            },
            hover_data=[
                "supplier_id",
                "country_name",
                "supplier_risk_score",
            ],
        )

        fig.update_xaxes(
            range=[0, 100]
        )

        fig.update_yaxes(
            range=[0, 100]
        )

        show_chart(
            fig,
            height=420,
            key="supplier_financial_compliance",
        )

    left, right = st.columns(2)

    with left:

        distribution = (
            data["supplier_risk_level"]
            .value_counts()
            .rename_axis("risk_level")
            .reset_index(name="supplier_count")
        )

        fig = px.pie(
            distribution,
            names="risk_level",
            values="supplier_count",
            hole=0.60,
            color="risk_level",
            color_discrete_map=RISK_COLORS,
            title="Supplier Risk Distribution",
        )

        fig.update_traces(
            textinfo="label+value"
        )

        show_chart(
            fig,
            height=390,
            key="supplier_risk_distribution",
        )

    with right:

        drivers = (
            data["primary_risk_driver"]
            .value_counts()
            .rename_axis("risk_driver")
            .reset_index(name="supplier_count")
            .sort_values("supplier_count")
        )

        fig = px.bar(
            drivers,
            x="supplier_count",
            y="risk_driver",
            orientation="h",
            title="Primary Supplier Risk Drivers",
            color_discrete_sequence=[
                COLORS["teal"]
            ],
            labels={
                "supplier_count":
                    "Number of Suppliers",
                "risk_driver":
                    "Primary Risk Driver",
            },
        )

        show_chart(
            fig,
            height=390,
            key="supplier_primary_drivers",
        )


# ==========================================================
# 7. INDIVIDUAL SUPPLIER SCORECARD
# ==========================================================

def render_supplier_scorecard(data):

    section("Individual Supplier Intelligence")

    ranked = data.sort_values(
        "supplier_risk_score",
        ascending=False,
    )

    names = ranked.set_index(
        "supplier_id"
    )["supplier_name"].to_dict()

    selected_id = st.selectbox(
        "Select supplier for detailed assessment",
        options=ranked["supplier_id"].tolist(),
        format_func=lambda value: (
            f"{value} | {names[value]}"
        ),
        key="individual_supplier",
    )

    supplier = ranked[
        ranked["supplier_id"] == selected_id
    ].iloc[0]

    st.subheader(
        supplier["supplier_name"]
    )

    st.caption(
        f"{supplier['supplier_id']} | "
        f"{supplier['country_name']} | "
        f"{supplier['supplier_type']}"
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Risk Score",
        f"{supplier['supplier_risk_score']:.2f}",
    )

    b.metric(
        "Risk Classification",
        supplier["supplier_risk_level"],
    )

    c.metric(
        "Total Shipments",
        number(supplier["shipment_count"]),
    )

    d.metric(
        "Disruption Rate",
        percentage(
            supplier["disruption_rate_pct"]
        ),
    )

    dimensions = {
        "Delivery": "delivery_risk",
        "Geographic": "geographic_risk",
        "Compliance": "compliance_risk",
        "Financial": "financial_risk",
        "Quality": "quality_risk",
        "Lead Time": "lead_time_risk",
    }

    left, right = st.columns(2)

    with left:

        fig = create_radar(
            labels=dimensions.keys(),
            values=[
                supplier[column]
                for column in dimensions.values()
            ],
            title="Supplier Risk Profile",
        )

        show_chart(
            fig,
            height=420,
            key="individual_supplier_radar",
        )

    with right:

        contributions = pd.DataFrame({
            "Risk Dimension":
                list(dimensions.keys()),

            "Contribution": [
                supplier[
                    f"{column}_contribution"
                ]
                for column in dimensions.values()
            ],
        }).sort_values("Contribution")

        fig = px.bar(
            contributions,
            x="Contribution",
            y="Risk Dimension",
            orientation="h",
            title="Weighted Risk Contributions",
            color_discrete_sequence=[
                COLORS["teal"]
            ],
        )

        show_chart(
            fig,
            height=420,
            key="individual_supplier_contribution",
        )

    details = pd.DataFrame({
        "Performance Indicator": [
            "Country",
            "Years in Operation",
            "Annual Capacity",
            "Observed On-Time Delivery",
            "Quality Acceptance",
            "Financial Stability",
            "Compliance Score",
            "Average Lead Time",
            "Shipment Fill Rate",
            "Cold Chain Capable",
            "Primary Risk Driver",
        ],

        "Value": [
            str(supplier["country_name"]),

            number(
                supplier["years_in_operation"]
            ),

            number(
                supplier["annual_capacity_units"]
            ),

            percentage(
                supplier["observed_on_time_pct"]
            ),

            percentage(
                supplier["quality_acceptance_rate"]
                * 100
            ),

            f"{supplier['financial_stability_score']:.2f}",

            f"{supplier['compliance_score']:.2f}",

            f"{supplier['average_lead_time_days']:.2f} days",

            percentage(
                supplier["fill_rate_pct"]
            ),

            str(supplier["cold_chain_capable"]),

            str(supplier["primary_risk_driver"]),
        ],
    })

    display_table(details)

    st.info(
        "Management review priority: "
        f"{supplier['primary_risk_driver']}. "
        "Evaluate the underlying risk factors "
        "and feasible mitigation options."
    )

    download_table(
        details,
        f"{selected_id}_scorecard.csv",
        "download_individual_supplier",
    )


# ==========================================================
# 8. SUPPLIER RISK REGISTER
# ==========================================================

def render_supplier_register(data):

    section("Supplier Risk Register")

    register = data[[
        "supplier_id",
        "supplier_name",
        "country_name",
        "supplier_type",
        "supplier_risk_score",
        "supplier_risk_level",
        "primary_risk_driver",
        "observed_on_time_pct",
        "disruption_rate_pct",
        "compliance_score",
        "financial_stability_score",
        "shipment_value_usd",
    ]].sort_values(
        "supplier_risk_score",
        ascending=False,
    )

    register = register.rename(columns={
        "supplier_id": "Supplier ID",
        "supplier_name": "Supplier",
        "country_name": "Country",
        "supplier_type": "Supplier Type",
        "supplier_risk_score": "Risk Score",
        "supplier_risk_level": "Risk Level",
        "primary_risk_driver": "Primary Risk Driver",
        "observed_on_time_pct": "On-Time Delivery (%)",
        "disruption_rate_pct": "Disruption Rate (%)",
        "compliance_score": "Compliance Score",
        "financial_stability_score": "Financial Stability",
        "shipment_value_usd": "Shipment Value (USD)",
    })

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Risk Score":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f",
                ),

            "Shipment Value (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),
        },
    )

    download_table(
        register,
        "supplier_risk_register.csv",
        "download_supplier_register",
    )


# ==========================================================
# 9. PRODUCT FILTERS
# ==========================================================

def filter_products(data):

    section("Product Intelligence Filters")

    a, b, c = st.columns(3)

    categories = a.multiselect(
        "Therapeutic category",
        options=sorted(
            data["therapeutic_category"].unique()
        ),
        key="product_category_filter",
    )

    criticalities = b.multiselect(
        "Product criticality",
        options=sorted(
            data["criticality"].unique()
        ),
        key="product_criticality_filter",
    )

    risks = c.multiselect(
        "Product risk classification",
        options=RISK_ORDER,
        key="product_risk_filter",
    )

    filtered = data.copy()

    if categories:

        filtered = filtered[
            filtered["therapeutic_category"]
            .isin(categories)
        ]

    if criticalities:

        filtered = filtered[
            filtered["criticality"]
            .isin(criticalities)
        ]

    if risks:

        filtered = filtered[
            filtered["product_risk_level"]
            .isin(risks)
        ]

    st.caption(
        "All product indicators below reflect "
        "the selected filters."
    )

    return filtered


# ==========================================================
# 10. PRODUCT VULNERABILITY KPIs
# ==========================================================

def render_product_kpis(data):

    section("Product Vulnerability Overview")

    high_risk = data[
        "product_risk_level"
    ].isin(
        ["High", "Critical"]
    ).sum()

    stockouts = (
        data["closing_stock_units"] <= 0
    ).sum()

    below_safety = (
        data["days_of_inventory"]
        < data["safety_stock_days"]
    ).sum()

    a, b, c, d = st.columns(4)

    a.metric(
        "Products Assessed",
        number(len(data)),
    )

    b.metric(
        "Average Product Risk",
        f"{data['product_risk_score'].mean():.2f}",
    )

    c.metric(
        "High / Critical Products",
        number(high_risk),
    )

    d.metric(
        "Monthly Demand Value",
        money(
            data["monthly_demand_value_usd"].sum()
        ),
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Critical Medicines",
        number(
            (data["criticality"] == "Critical").sum()
        ),
    )

    b.metric(
        "Products Below Safety Stock",
        number(below_safety),
    )

    c.metric(
        "Stocked-Out Products",
        number(stockouts),
    )

    d.metric(
        "Average Effective Suppliers",
        f"{data['effective_supplier_count'].mean():.2f}",
    )

    st.caption(
        "Stockouts may also be included in "
        "the below-safety-stock count. "
        "Inventory reflects the latest available "
        "synthetic monthly records."
    )


# ==========================================================
# 11. PRODUCT RISK ANALYSIS
# ==========================================================

def render_product_ranking(data):

    section("Product Vulnerability Intelligence")

    ranked = data.nlargest(
        15,
        "product_risk_score",
    ).sort_values(
        "product_risk_score"
    )

    fig = px.bar(
        ranked,
        x="product_risk_score",
        y="product_name",
        color="product_risk_level",
        orientation="h",
        color_discrete_map=RISK_COLORS,
        title="Top 15 Products by Vulnerability",
        labels={
            "product_risk_score": "Risk Score",
            "product_name": "Product",
            "product_risk_level": "Risk Level",
        },
        hover_data=[
            "product_id",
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
        height=550,
        key="product_risk_ranking",
    )

    left, right = st.columns(2)

    with left:

        fig = px.scatter(
            data,
            x="supplier_hhi",
            y="product_risk_score",
            size="monthly_demand_value_usd",
            color="product_risk_level",
            hover_name="product_name",
            color_discrete_map=RISK_COLORS,
            title="Supplier Concentration vs. Product Risk",
            labels={
                "supplier_hhi": "Supplier HHI",
                "product_risk_score": "Product Risk",
                "product_risk_level": "Risk Level",
            },
            hover_data=[
                "criticality",
                "effective_supplier_count",
                "largest_supplier_share_pct",
            ],
        )

        fig.update_xaxes(
            range=[0, 1]
        )

        fig.update_yaxes(
            range=[0, 100]
        )

        show_chart(
            fig,
            height=430,
            key="product_concentration_scatter",
        )

    with right:

        fig = px.scatter(
            data,
            x="days_of_inventory",
            y="product_risk_score",
            size="monthly_demand_value_usd",
            color="criticality",
            hover_name="product_name",
            title="Inventory Coverage vs. Product Risk",
            labels={
                "days_of_inventory":
                    "Days of Inventory",
                "product_risk_score":
                    "Product Risk Score",
                "criticality":
                    "Product Criticality",
            },
            hover_data=[
                "safety_stock_days",
                "inventory_status",
                "primary_risk_driver",
            ],
        )

        fig.update_yaxes(
            range=[0, 100]
        )

        show_chart(
            fig,
            height=430,
            key="product_inventory_scatter",
        )

    st.caption(
        "Supplier concentration and inventory "
        "coverage are components of the product "
        "risk methodology. These relationships "
        "are descriptive, not independent "
        "causal evidence."
    )


# ==========================================================
# 12. PRODUCT CONCENTRATION INTELLIGENCE
# ==========================================================

def render_concentration(data):

    section("Supplier Diversification Intelligence")

    left, right = st.columns(2)

    with left:

        ranked = data.nlargest(
            15,
            "largest_supplier_share_pct",
        ).sort_values(
            "largest_supplier_share_pct"
        )

        fig = px.bar(
            ranked,
            x="largest_supplier_share_pct",
            y="product_id",
            orientation="h",
            title="Largest Supplier Allocation Shares",
            color_discrete_sequence=[
                COLORS["orange"]
            ],
            labels={
                "largest_supplier_share_pct":
                    "Largest Supplier Share (%)",
                "product_id": "Product",
            },
            hover_data=[
                "product_name",
                "effective_supplier_count",
                "supplier_hhi",
            ],
        )

        fig.update_xaxes(
            range=[0, 100],
            ticksuffix="%",
        )

        show_chart(
            fig,
            height=480,
            key="product_largest_supplier_share",
        )

    with right:

        distribution = (
            data["concentration_level"]
            .value_counts()
            .rename_axis("concentration_level")
            .reset_index(name="product_count")
        )

        fig = px.pie(
            distribution,
            names="concentration_level",
            values="product_count",
            hole=0.60,
            title="Product Concentration Classification",
        )

        fig.update_traces(
            textinfo="label+value"
        )

        show_chart(
            fig,
            height=480,
            key="product_concentration_distribution",
        )

    st.caption(
        "Supplier HHI is calculated from contractual "
        "allocation shares. Effective supplier count "
        "represents equivalent equally weighted "
        "suppliers. These indicators do not establish "
        "available replacement capacity."
    )


# ==========================================================
# 13. INDIVIDUAL PRODUCT SCORECARD
# ==========================================================

def render_product_scorecard(data):

    section("Individual Product Intelligence")

    ranked = data.sort_values(
        "product_risk_score",
        ascending=False,
    )

    names = ranked.set_index(
        "product_id"
    )["product_name"].to_dict()

    selected_id = st.selectbox(
        "Select pharmaceutical product",
        options=ranked["product_id"].tolist(),
        format_func=lambda value: (
            f"{value} | {names[value]}"
        ),
        key="individual_product",
    )

    product = ranked[
        ranked["product_id"] == selected_id
    ].iloc[0]

    st.subheader(
        product["product_name"]
    )

    st.caption(
        f"{product['product_id']} | "
        f"{product['therapeutic_category']} | "
        f"{product['criticality']}"
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Product Risk Score",
        f"{product['product_risk_score']:.2f}",
    )

    b.metric(
        "Risk Classification",
        product["product_risk_level"],
    )

    c.metric(
        "Days of Inventory",
        f"{product['days_of_inventory']:.2f}",
    )

    d.metric(
        "Supplier HHI",
        f"{product['supplier_hhi']:.4f}",
    )

    dimensions = {
        "Supplier Risk": "supplier_risk",
        "Concentration": "concentration_risk",
        "Inventory": "inventory_risk",
        "Criticality": "criticality_risk",
        "Cold Chain": "cold_chain_risk",
    }

    left, right = st.columns(2)

    with left:

        fig = create_radar(
            labels=dimensions.keys(),
            values=[
                product[column]
                for column in dimensions.values()
            ],
            title="Product Vulnerability Profile",
        )

        show_chart(
            fig,
            height=420,
            key="individual_product_radar",
        )

    with right:

        contributions = pd.DataFrame({
            "Risk Dimension":
                list(dimensions.keys()),

            "Contribution": [
                product[
                    f"{column}_contribution"
                ]
                for column in dimensions.values()
            ],
        }).sort_values("Contribution")

        fig = px.bar(
            contributions,
            x="Contribution",
            y="Risk Dimension",
            orientation="h",
            title="Weighted Product Risk Contributions",
            color_discrete_sequence=[
                COLORS["teal"]
            ],
        )

        show_chart(
            fig,
            height=420,
            key="individual_product_contribution",
        )

    details = pd.DataFrame({
        "Product Indicator": [
            "Therapeutic Category",
            "Criticality",
            "Monthly Demand",
            "Closing Inventory",
            "Days of Inventory",
            "Safety Stock Requirement",
            "Inventory Status",
            "Number of Suppliers",
            "Effective Suppliers",
            "Largest Supplier Share",
            "Cold Chain Required",
            "Primary Risk Driver",
        ],

        "Value": [
            str(product["therapeutic_category"]),

            str(product["criticality"]),

            number(product["monthly_demand_units"]),

            number(product["closing_stock_units"]),

            f"{product['days_of_inventory']:.2f} days",

            f"{product['safety_stock_days']:.2f} days",

            str(product["inventory_status"]),

            number(product["supplier_count"]),

            f"{product['effective_supplier_count']:.2f}",

            percentage(
                product["largest_supplier_share_pct"]
            ),

            str(product["cold_chain_required"]),

            str(product["primary_risk_driver"]),
        ],
    })

    display_table(details)

    st.markdown(
        "**Recommended management action**"
    )

    st.info(
        str(product["recommended_action"])
    )

    download_table(
        details,
        f"{selected_id}_scorecard.csv",
        "download_individual_product",
    )


# ==========================================================
# 14. PRODUCT RISK REGISTER
# ==========================================================

def render_product_register(data):

    section("Product Risk Register")

    register = data[[
        "product_id",
        "product_name",
        "therapeutic_category",
        "criticality",
        "product_risk_score",
        "product_risk_level",
        "supplier_hhi",
        "effective_supplier_count",
        "days_of_inventory",
        "inventory_status",
        "primary_risk_driver",
        "recommended_action",
    ]].sort_values(
        "product_risk_score",
        ascending=False,
    )

    register = register.rename(columns={
        "product_id": "Product ID",
        "product_name": "Product",
        "therapeutic_category": "Category",
        "criticality": "Criticality",
        "product_risk_score": "Risk Score",
        "product_risk_level": "Risk Level",
        "supplier_hhi": "Supplier HHI",
        "effective_supplier_count": "Effective Suppliers",
        "days_of_inventory": "Days of Inventory",
        "inventory_status": "Inventory Status",
        "primary_risk_driver": "Primary Risk Driver",
        "recommended_action": "Recommended Action",
    })

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Risk Score":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f",
                ),

            "Supplier HHI":
                st.column_config.NumberColumn(
                    format="%.4f"
                ),

            "Effective Suppliers":
                st.column_config.NumberColumn(
                    format="%.2f"
                ),
        },
    )

    download_table(
        register,
        "product_risk_register.csv",
        "download_product_register",
    )


# ==========================================================
# 15. MANAGEMENT RECOMMENDATIONS
# ==========================================================

def render_recommendations(
    data,
    entity_type,
):

    section("Management Review Priorities")

    if entity_type == "Supplier":

        ranked = data.nlargest(
            10,
            "supplier_risk_score",
        ).copy()

        recommendations = ranked[[
            "supplier_id",
            "supplier_name",
            "supplier_risk_score",
            "primary_risk_driver",
        ]].copy()

        recommendations.columns = [
            "Supplier ID",
            "Supplier",
            "Risk Score",
            "Primary Risk Driver",
        ]

        recommendations["Recommended Action"] = (
            "Investigate the primary risk driver "
            "and evaluate feasible mitigation."
        )

    else:

        ranked = data.nlargest(
            10,
            "product_risk_score",
        ).copy()

        recommendations = ranked[[
            "product_id",
            "product_name",
            "product_risk_score",
            "primary_risk_driver",
            "recommended_action",
        ]].copy()

        recommendations.columns = [
            "Product ID",
            "Product",
            "Risk Score",
            "Primary Risk Driver",
            "Recommended Action",
        ]

    display_table(recommendations)

    download_table(
        recommendations,
        f"{entity_type.lower()}_management_priorities.csv",
        f"download_{entity_type.lower()}_priorities",
    )

    st.caption(
        "These priorities are ranked using "
        "the existing composite risk scores "
        "within the selected scope. "
        "They are illustrative and require "
        "human review."
    )


# ==========================================================
# 16. SUPPLIER INTELLIGENCE TAB
# ==========================================================

def render_supplier_tab(suppliers):

    filtered = filter_suppliers(
        suppliers
    )

    if filtered.empty:

        st.warning(
            "No suppliers match the selected filters."
        )

        return

    render_supplier_kpis(filtered)

    render_supplier_ranking(filtered)

    render_supplier_performance(filtered)

    render_supplier_scorecard(filtered)

    render_supplier_register(filtered)

    render_recommendations(
        filtered,
        "Supplier",
    )


# ==========================================================
# 17. PRODUCT INTELLIGENCE TAB
# ==========================================================

def render_product_tab(products):

    filtered = filter_products(
        products
    )

    if filtered.empty:

        st.warning(
            "No products match the selected filters."
        )

        return

    render_product_kpis(filtered)

    render_product_ranking(filtered)

    render_concentration(filtered)

    render_product_scorecard(filtered)

    render_product_register(filtered)

    render_recommendations(
        filtered,
        "Product",
    )


# ==========================================================
# 18. MAIN DASHBOARD
# ==========================================================

def render():

    header(
        "Supplier & Product Intelligence",
        "Supplier performance, pharmaceutical "
        "product vulnerability, diversification "
        "and supply continuity assessment.",
    )

    suppliers, products = load_data()

    supplier_tab, product_tab = st.tabs([
        "Supplier Intelligence",
        "Product Intelligence",
    ])

    with supplier_tab:

        render_supplier_tab(
            suppliers
        )

    with product_tab:

        render_product_tab(
            products
        )

    st.info(
        "All supplier and product assessments "
        "are based on synthetic pharmaceutical "
        "supply chain data. Risk scores are "
        "illustrative composite indicators, "
        "not calibrated disruption probabilities."
    )


# ==========================================================
# END OF MODULE
# ==========================================================
