
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Global Risk Intelligence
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
    query,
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
# 1. GEOGRAPHIC DATA LOADING
# ==========================================================

def load_data():

    countries = query(
        "SELECT * FROM vw_country_exposure"
    )

    risk = read_csv(
        "country_risk_assessment.csv"
    )

    risk_columns = [
        "country_code",
        "average_supplier_risk",
        "maximum_supplier_risk",
        "risk_adjusted_procurement_value_usd",
        "country_supplier_risk_level",
    ]

    data = countries.merge(
        risk[risk_columns],
        on="country_code",
        how="left",
        validate="one_to_one",
    )

    data["procurement_share_pct"] = (
        data["shipment_value_usd"]
        / data["shipment_value_usd"].sum()
        * 100
    )

    return data.sort_values(
        "shipment_value_usd",
        ascending=False,
    )


# ==========================================================
# 2. GEOGRAPHIC CONCENTRATION
# ==========================================================

def calculate_concentration(data):

    total_value = data[
        "shipment_value_usd"
    ].sum()

    if total_value <= 0:

        return {
            "hhi": 0.0,
            "effective_countries": 0.0,
            "largest_share": 0.0,
            "top_three_share": 0.0,
        }

    shares = (
        data["shipment_value_usd"]
        / total_value
    )

    hhi = float(
        (shares ** 2).sum()
    )

    return {
        "hhi": hhi,

        "effective_countries": (
            1 / hhi if hhi > 0 else 0
        ),

        "largest_share": float(
            shares.max() * 100
        ),

        "top_three_share": float(
            shares.nlargest(3).sum() * 100
        ),
    }


# ==========================================================
# 3. GEOGRAPHIC KPI CARDS
# ==========================================================

def render_kpis(data):

    section("Global Procurement Overview")

    total_value = data[
        "shipment_value_usd"
    ].sum()

    weighted_risk = (
        (
            data["country_risk_score"]
            * data["shipment_value_usd"]
        ).sum()
        / total_value
        if total_value > 0
        else 0
    )

    total_shipments = data[
        "shipment_count"
    ].sum()

    disruption_rate = (
        data["disrupted_shipments"].sum()
        / total_shipments
        * 100
        if total_shipments > 0
        else 0
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Supplier Countries",
        number(data["country_code"].nunique()),
    )

    b.metric(
        "Geographic Regions",
        number(data["region"].nunique()),
    )

    c.metric(
        "Total Suppliers",
        number(data["supplier_count"].sum()),
    )

    d.metric(
        "Procurement Exposure",
        money(total_value),
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Shipments",
        number(total_shipments),
    )

    b.metric(
        "Disrupted Shipments",
        number(data["disrupted_shipments"].sum()),
    )

    c.metric(
        "Disruption Rate",
        percentage(disruption_rate),
    )

    d.metric(
        "Weighted Country Risk",
        f"{weighted_risk:.2f} / 100",
    )

    st.caption(
        "Country risk is weighted by historical "
        "shipment value. It is a synthetic composite "
        "risk indicator, not a disruption probability."
    )


# ==========================================================
# 4. INTERACTIVE GEOGRAPHIC FILTERS
# ==========================================================

def render_filters(data):

    section("Geographic Intelligence Filters")

    left, right = st.columns(2)

    regions = sorted(
        data["region"].dropna().unique()
    )

    selected_regions = left.multiselect(
        "Select geographic regions",
        options=regions,
        default=[],
        key="global_region_filter",
    )

    filtered = data.copy()

    if selected_regions:

        filtered = filtered[
            filtered["region"].isin(
                selected_regions
            )
        ]

    countries = sorted(
        filtered["country_name"].unique()
    )

    selected_countries = right.multiselect(
        "Select supplier countries",
        options=countries,
        default=[],
        key="global_country_filter",
    )

    if selected_countries:

        filtered = filtered[
            filtered["country_name"].isin(
                selected_countries
            )
        ]

    st.caption(
        "Leave filters empty to display all "
        "available regions and countries. "
        "The enterprise overview above remains "
        "unfiltered."
    )

    return filtered


# ==========================================================
# 5. INTERACTIVE WORLD RISK MAP
# ==========================================================

def render_world_map(data):

    section("Global Geographic Risk Map")

    indicators = {
        "Composite Country Risk":
            "country_risk_score",

        "Geopolitical Risk":
            "geopolitical_risk",

        "Logistics Risk":
            "logistics_risk",

        "Regulatory Risk":
            "regulatory_risk",

        "Average Supplier Risk":
            "average_supplier_risk",

        "Observed Disruption Rate":
            "disruption_rate_pct",

        "Procurement Exposure Share":
            "procurement_share_pct",
    }

    selected_indicator = st.selectbox(
        "Map intelligence indicator",
        options=list(indicators.keys()),
        key="global_map_indicator",
    )

    selected_column = indicators[
        selected_indicator
    ]

    fig = px.choropleth(
        data,
        locations="country_code",
        locationmode="ISO-3",
        color=selected_column,
        hover_name="country_name",
        hover_data={
            "country_code": False,
            "region": True,
            "supplier_count": True,
            "shipment_count": True,
            "shipment_value_usd": ":,.0f",
            "country_risk_score": ":.2f",
            "disruption_rate_pct": ":.2f",
            "procurement_share_pct": ":.2f",
        },
        color_continuous_scale=[
            [0.00, "#16A34A"],
            [0.25, "#84CC16"],
            [0.50, "#D4A017"],
            [0.75, "#EA580C"],
            [1.00, "#DC2626"],
        ],
        range_color=(0, 100),
        projection="natural earth",
        title=selected_indicator,
        labels={
            selected_column: selected_indicator,
            "supplier_count": "Suppliers",
            "shipment_count": "Shipments",
            "shipment_value_usd":
                "Shipment Value (USD)",
            "country_risk_score":
                "Country Risk",
            "disruption_rate_pct":
                "Disruption Rate (%)",
            "procurement_share_pct":
                "Procurement Share (%)",
        },
    )

    fig.update_geos(
        showframe=False,
        showcoastlines=True,
        coastlinecolor="#CBD5E1",
        showcountries=True,
        countrycolor="#FFFFFF",
        showland=True,
        landcolor="#E2E8F0",
        showocean=True,
        oceancolor="#F1F5F9",
        bgcolor="#FFFFFF",
    )

    fig.update_layout(
        coloraxis_colorbar={
            "title": "Score / %",
            "thickness": 15,
            "len": 0.70,
        }
    )

    show_chart(
        fig,
        height=520,
        key="global_world_risk_map",
    )

    st.caption(
        "All mapped risk scores and procurement "
        "exposures are synthetic. They do not "
        "represent actual geopolitical assessments "
        "of the countries displayed. Grey countries "
        "are outside the selected dataset."
    )


# ==========================================================
# 6. PROCUREMENT EXPOSURE ANALYSIS
# ==========================================================

def render_exposure(data):

    section("Geographic Procurement Exposure")

    left, right = st.columns(2)

    with left:

        ranked = data.sort_values(
            "shipment_value_usd"
        )

        fig = px.bar(
            ranked,
            x="shipment_value_usd",
            y="country_name",
            orientation="h",
            title="Procurement Exposure by Country",
            color_discrete_sequence=[
                COLORS["teal"]
            ],
            labels={
                "shipment_value_usd":
                    "Shipment Value (USD)",
                "country_name": "Country",
            },
            hover_data=[
                "supplier_count",
                "procurement_share_pct",
            ],
        )

        fig.update_xaxes(
            tickprefix="$",
            tickformat="~s",
        )

        show_chart(
            fig,
            height=450,
            key="global_country_exposure",
        )

    with right:

        regional = (
            data.groupby(
                "region",
                as_index=False,
            )
            .agg(
                shipment_value_usd=(
                    "shipment_value_usd",
                    "sum",
                )
            )
        )

        fig = px.pie(
            regional,
            names="region",
            values="shipment_value_usd",
            hole=0.60,
            title="Procurement Exposure by Region",
        )

        fig.update_traces(
            textinfo="label+percent"
        )

        show_chart(
            fig,
            height=450,
            key="global_regional_exposure",
        )

    st.caption(
        "Regional chart percentages are calculated "
        "within the selected geographic scope."
    )


# ==========================================================
# 7. GEOGRAPHIC CONCENTRATION INTELLIGENCE
# ==========================================================

def render_concentration(data):

    section("Geographic Concentration Intelligence")

    concentration = calculate_concentration(
        data
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Geographic HHI",
        f"{concentration['hhi']:.4f}",
    )

    b.metric(
        "Effective Countries",
        f"{concentration['effective_countries']:.2f}",
    )

    c.metric(
        "Largest Country Share",
        percentage(
            concentration["largest_share"]
        ),
    )

    d.metric(
        "Top 3 Country Share",
        percentage(
            concentration["top_three_share"]
        ),
    )

    ranked = data.sort_values(
        "shipment_value_usd",
        ascending=False,
    ).copy()

    total_value = ranked[
        "shipment_value_usd"
    ].sum()

    ranked["selected_scope_share_pct"] = (
        ranked["shipment_value_usd"]
        / total_value
        * 100
        if total_value > 0
        else 0
    )

    ranked["cumulative_share_pct"] = (
        ranked["selected_scope_share_pct"]
        .cumsum()
    )

    fig = px.line(
        ranked,
        x="country_name",
        y="cumulative_share_pct",
        markers=True,
        title="Cumulative Geographic Procurement Exposure",
        labels={
            "country_name": "Supplier Country",
            "cumulative_share_pct":
                "Cumulative Procurement Share (%)",
        },
        color_discrete_sequence=[
            COLORS["teal"]
        ],
    )

    fig.update_xaxes(
        categoryorder="array",
        categoryarray=ranked[
            "country_name"
        ].tolist(),
    )

    fig.update_yaxes(
        range=[0, 105],
        ticksuffix="%",
    )

    fig.add_hline(
        y=80,
        line_dash="dash",
        line_color=COLORS["orange"],
        annotation_text="80% exposure reference",
    )

    show_chart(
        fig,
        height=380,
        key="global_cumulative_exposure",
    )

    with st.expander(
        "Understanding geographic concentration"
    ):

        st.markdown(
            """
**Herfindahl–Hirschman Index (HHI)**

The index is calculated as the sum of squared
country-level procurement shares.

A higher value indicates greater geographic
concentration. A value of 1 indicates that all
selected procurement exposure is concentrated
in one country.

**Effective number of countries**

Calculated as 1 divided by HHI. It represents
the equivalent number of equally weighted
sourcing countries.

These measures describe historical procurement
concentration within the selected geographic
scope. They do not independently establish
supply chain resilience.
            """
        )


# ==========================================================
# 8. COUNTRY RISK COMPARISON
# ==========================================================

def render_risk_comparison(data):

    section("Country Risk and Disruption Intelligence")

    left, right = st.columns(2)

    with left:

        ranked = data.sort_values(
            "country_risk_score"
        )

        fig = px.bar(
            ranked,
            x="country_risk_score",
            y="country_name",
            orientation="h",
            color="country_risk_score",
            color_continuous_scale=[
                "#16A34A",
                "#D4A017",
                "#DC2626",
            ],
            range_color=[0, 100],
            title="Composite Country Risk Ranking",
            labels={
                "country_risk_score":
                    "Country Risk Score",
                "country_name": "Country",
            },
        )

        fig.update_xaxes(
            range=[0, 100]
        )

        fig.update_layout(
            coloraxis_showscale=False
        )

        show_chart(
            fig,
            height=450,
            key="global_country_ranking",
        )

    with right:

        fig = px.scatter(
            data,
            x="country_risk_score",
            y="disruption_rate_pct",
            size="shipment_value_usd",
            color="region",
            hover_name="country_name",
            size_max=55,
            title="Country Risk vs. Observed Disruptions",
            labels={
                "country_risk_score":
                    "Composite Country Risk",
                "disruption_rate_pct":
                    "Observed Disruption Rate (%)",
                "shipment_value_usd":
                    "Shipment Value (USD)",
                "region": "Region",
            },
            hover_data=[
                "supplier_count",
                "shipment_count",
                "average_delay_days",
            ],
        )

        fig.update_xaxes(
            range=[0, 100]
        )

        fig.update_yaxes(
            ticksuffix="%",
            rangemode="tozero",
        )

        show_chart(
            fig,
            height=450,
            key="global_risk_disruption_scatter",
        )

    st.caption(
        "Bubble size represents historical shipment "
        "value. Associations shown in the scatter "
        "plot do not establish causation."
    )


# ==========================================================
# 9. MULTIDIMENSIONAL COUNTRY RISK
# ==========================================================

def render_risk_dimensions(data):

    section("Multidimensional Country Risk Assessment")

    dimensions = [
        "geopolitical_risk",
        "logistics_risk",
        "regulatory_risk",
        "country_risk_score",
    ]

    heatmap = (
        data.set_index("country_name")[dimensions]
        .copy()
    )

    heatmap.columns = [
        "Geopolitical",
        "Logistics",
        "Regulatory",
        "Composite Risk",
    ]

    fig = px.imshow(
        heatmap,
        text_auto=".1f",
        aspect="auto",
        color_continuous_scale=[
            "#16A34A",
            "#FACC15",
            "#DC2626",
        ],
        zmin=0,
        zmax=100,
        title="Country Risk Dimension Heatmap",
        labels={
            "x": "Risk Dimension",
            "y": "Country",
            "color": "Risk Score",
        },
    )

    show_chart(
        fig,
        height=max(400, len(data) * 35 + 130),
        key="global_country_risk_heatmap",
    )


# ==========================================================
# 10. COUNTRY RISK REGISTER
# ==========================================================

def render_country_register(data):

    section("Country Risk Register")

    register = data[[
        "country_code",
        "country_name",
        "region",
        "supplier_count",
        "shipment_count",
        "shipment_value_usd",
        "procurement_share_pct",
        "country_risk_score",
        "average_supplier_risk",
        "country_supplier_risk_level",
        "disruption_rate_pct",
        "average_delay_days",
    ]].copy()

    register = register.sort_values(
        "country_risk_score",
        ascending=False,
    )

    register.columns = [
        "Country Code",
        "Country",
        "Region",
        "Suppliers",
        "Shipments",
        "Shipment Value (USD)",
        "Enterprise Procurement Share (%)",
        "Country Risk Score",
        "Average Supplier Risk",
        "Supplier Risk Classification",
        "Disruption Rate (%)",
        "Average Delay (Days)",
    ]

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={

            "Shipment Value (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),

            "Country Risk Score":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f",
                ),

            "Average Supplier Risk":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f",
                ),

            "Enterprise Procurement Share (%)":
                st.column_config.NumberColumn(
                    format="%.2f%%"
                ),

            "Disruption Rate (%)":
                st.column_config.NumberColumn(
                    format="%.2f%%"
                ),
        },
    )

    st.caption(
        "Procurement share in this register is "
        "relative to the complete enterprise dataset. "
        "Supplier risk classification is distinct "
        "from the composite country risk score."
    )

    download_table(
        register,
        "global_country_risk_register.csv",
        "download_global_country_register",
    )


# ==========================================================
# 11. GEOGRAPHIC MANAGEMENT RECOMMENDATIONS
# ==========================================================

def render_recommendations(data):

    section("Geographic Management Recommendations")

    highest_risk = data.nlargest(
        1,
        "country_risk_score",
    ).iloc[0]

    largest_exposure = data.nlargest(
        1,
        "shipment_value_usd",
    ).iloc[0]

    highest_disruption = data.nlargest(
        1,
        "disruption_rate_pct",
    ).iloc[0]

    highest_delay = data.nlargest(
        1,
        "average_delay_days",
    ).iloc[0]

    concentration = calculate_concentration(
        data
    )

    recommendations = pd.DataFrame([

        {
            "Review Priority":
                "Geographic Risk",

            "Country":
                highest_risk["country_name"],

            "Evidence": (
                "Highest composite country risk: "
                f"{highest_risk['country_risk_score']:.2f}"
            ),

            "Recommended Action": (
                "Review country-specific risk drivers "
                "and evaluate feasible sourcing "
                "alternatives."
            ),
        },

        {
            "Review Priority":
                "Procurement Dependency",

            "Country":
                largest_exposure["country_name"],

            "Evidence": (
                "Largest historical procurement "
                "exposure: "
                f"{money(largest_exposure['shipment_value_usd'])}"
            ),

            "Recommended Action": (
                "Assess geographic dependency and "
                "evaluate supplier diversification."
            ),
        },

        {
            "Review Priority":
                "Disruption Performance",

            "Country":
                highest_disruption["country_name"],

            "Evidence": (
                "Highest observed disruption rate: "
                f"{highest_disruption['disruption_rate_pct']:.2f}%"
            ),

            "Recommended Action": (
                "Investigate disruption causes and "
                "review supplier continuity measures."
            ),
        },

        {
            "Review Priority":
                "Logistics Reliability",

            "Country":
                highest_delay["country_name"],

            "Evidence": (
                "Highest average delivery delay: "
                f"{highest_delay['average_delay_days']:.2f} days"
            ),

            "Recommended Action": (
                "Review logistics arrangements and "
                "evaluate alternative transportation "
                "and lead-time assumptions."
            ),
        },

        {
            "Review Priority":
                "Geographic Concentration",

            "Country":
                "Selected geographic scope",

            "Evidence": (
                "Top three countries represent "
                f"{concentration['top_three_share']:.2f}% "
                "of selected procurement exposure."
            ),

            "Recommended Action": (
                "Evaluate concentration sensitivity "
                "through disruption scenarios and "
                "qualified alternative sourcing."
            ),
        },
    ])

    display_table(recommendations)

    download_table(
        recommendations,
        "global_management_recommendations.csv",
        "download_global_recommendations",
    )

    st.caption(
        "Recommendations are generated from the "
        "selected synthetic dataset. They are "
        "illustrative management review priorities, "
        "not actual country risk advisories."
    )


# ==========================================================
# 12. MAIN GLOBAL RISK DASHBOARD
# ==========================================================

def render():

    header(
        "Global Risk Intelligence",
        "Geographic procurement exposure, "
        "country-level vulnerability and "
        "international supply chain resilience.",
    )

    data = load_data()

    render_kpis(data)

    filtered = render_filters(data)

    if filtered.empty:

        st.warning(
            "No countries match the selected filters."
        )

        return

    render_world_map(filtered)

    render_exposure(filtered)

    render_concentration(filtered)

    render_risk_comparison(filtered)

    render_risk_dimensions(filtered)

    render_country_register(filtered)

    render_recommendations(filtered)

    st.info(
        "All geographic risk scores, procurement "
        "exposures and disruption observations are "
        "synthetic and intended for research and "
        "portfolio demonstration only."
    )


# ==========================================================
# END OF MODULE
# ==========================================================
