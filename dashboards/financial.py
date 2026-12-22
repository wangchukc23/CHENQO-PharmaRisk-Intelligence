
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Financial & Decision Intelligence
Version: 1.0
Turning Data into Tomorrow
============================================================
"""

import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from dashboards.common import (
    COLORS,
    RISK_COLORS,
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
# 1. FINANCIAL CONFIGURATION
# ==========================================================

STRATEGY_COLORS = {
    "No Mitigation": "#DC2626",
    "Alternative Sourcing": "#D4A017",
    "Emergency Procurement": "#168B91",
    "Combined Response": "#16A34A",
}


# ==========================================================
# 2. LOAD FINANCIAL DATA
# ==========================================================

def load_data():

    financial = query(
        """
        SELECT *
        FROM vw_financial_exposure
        """
    )

    risk = read_csv(
        "product_risk_assessment.csv"
    )

    risk_columns = [
        "product_id",
        "product_risk_score",
        "product_risk_level",
        "primary_risk_driver",
        "recommended_action",
    ]

    financial = financial.merge(
        risk[risk_columns],
        on="product_id",
        how="left",
        validate="one_to_one",
    )

    if financial["product_risk_score"].isna().any():

        raise ValueError(
            "Financial products could not be "
            "fully reconciled with risk assessments."
        )

    financial["disrupted_value_share_pct"] = (
        financial["disrupted_shipment_value_usd"]
        .div(
            financial[
                "total_procurement_value_usd"
            ].replace(0, np.nan)
        )
        .mul(100)
        .fillna(0)
    )

    financial["unreceived_value_share_pct"] = (
        financial["unreceived_goods_value_usd"]
        .div(
            financial[
                "total_procurement_value_usd"
            ].replace(0, np.nan)
        )
        .mul(100)
        .fillna(0)
    )

    comparison = read_csv(
        "simulation_strategy_comparison.csv"
    )

    recommendations = read_csv(
        "simulation_recommendations.csv"
    )

    return financial, comparison, recommendations


# ==========================================================
# 3. FINANCIAL KPI CALCULATIONS
# ==========================================================

def calculate_financial_kpis(data):

    procurement = float(
        data["total_procurement_value_usd"].sum()
    )

    disrupted = float(
        data["disrupted_shipment_value_usd"].sum()
    )

    unreceived = float(
        data["unreceived_goods_value_usd"].sum()
    )

    freight = float(
        data["total_freight_cost_usd"].sum()
    )

    return {
        "products": len(data),

        "procurement_value": procurement,

        "disrupted_value": disrupted,

        "unreceived_value": unreceived,

        "freight_cost": freight,

        "unreceived_units": int(
            data["unreceived_units"].sum()
        ),

        "disrupted_share_pct": (
            disrupted / procurement * 100
            if procurement > 0 else 0
        ),

        "unreceived_share_pct": (
            unreceived / procurement * 100
            if procurement > 0 else 0
        ),

        "freight_share_pct": (
            freight / procurement * 100
            if procurement > 0 else 0
        ),
    }


# ==========================================================
# 4. FINANCIAL FILTERS
# ==========================================================

def filter_financial(data):

    section("Financial Intelligence Filters")

    a, b, c = st.columns(3)

    categories = a.multiselect(
        "Therapeutic category",
        options=sorted(
            data["therapeutic_category"].unique()
        ),
        key="financial_category_filter",
    )

    criticalities = b.multiselect(
        "Product criticality",
        options=sorted(
            data["criticality"].unique()
        ),
        key="financial_criticality_filter",
    )

    risks = c.multiselect(
        "Product risk level",
        options=[
            "Low",
            "Moderate",
            "High",
            "Critical",
        ],
        key="financial_risk_filter",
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
        "Financial filters apply to the historical "
        "financial exposure section. Predefined "
        "disruption simulations remain "
        "enterprise-wide."
    )

    return filtered


# ==========================================================
# 5. FINANCIAL OVERVIEW
# ==========================================================

def render_financial_overview(data):

    section("Financial Exposure Overview")

    kpi = calculate_financial_kpis(data)

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Procurement Value",
        money(kpi["procurement_value"]),
    )

    b.metric(
        "Disrupted Shipment Value",
        money(kpi["disrupted_value"]),
    )

    c.metric(
        "Unreceived Goods Value",
        money(kpi["unreceived_value"]),
    )

    d.metric(
        "Total Freight Cost",
        money(kpi["freight_cost"]),
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Disrupted Value Share",
        percentage(
            kpi["disrupted_share_pct"]
        ),
    )

    b.metric(
        "Unreceived Value Share",
        percentage(
            kpi["unreceived_share_pct"]
        ),
    )

    c.metric(
        "Freight-to-Procurement Ratio",
        percentage(
            kpi["freight_share_pct"]
        ),
    )

    d.metric(
        "Unreceived Units",
        number(kpi["unreceived_units"]),
    )

    st.info(
        "Disrupted shipment value represents "
        "the value of shipments associated "
        "with disruption events. It is not "
        "equivalent to realized financial loss. "
        "Unreceived goods value is a valuation "
        "of the recorded quantity shortfall, "
        "not a confirmed accounting write-off."
    )


# ==========================================================
# 6. CATEGORY FINANCIAL EXPOSURE
# ==========================================================

def render_category_exposure(data):

    section("Therapeutic Category Financial Exposure")

    category = (
        data.groupby(
            "therapeutic_category",
            as_index=False,
        )[
            [
                "total_procurement_value_usd",
                "disrupted_shipment_value_usd",
                "unreceived_goods_value_usd",
                "total_freight_cost_usd",
            ]
        ]
        .sum()
    )

    category["disrupted_share_pct"] = (
        category["disrupted_shipment_value_usd"]
        .div(
            category[
                "total_procurement_value_usd"
            ].replace(0, np.nan)
        )
        .mul(100)
        .fillna(0)
    )

    left, right = st.columns(2)

    with left:

        ranked = category.sort_values(
            "total_procurement_value_usd"
        )

        fig = px.bar(
            ranked,
            x="total_procurement_value_usd",
            y="therapeutic_category",
            orientation="h",
            title="Procurement Value by Category",
            color_discrete_sequence=[
                COLORS["teal"]
            ],
            labels={
                "total_procurement_value_usd":
                    "Procurement Value (USD)",
                "therapeutic_category":
                    "Therapeutic Category",
            },
        )

        fig.update_xaxes(
            tickprefix="$",
            tickformat="~s",
        )

        show_chart(
            fig,
            height=450,
            key="financial_category_procurement",
        )

    with right:

        ranked = category.sort_values(
            "unreceived_goods_value_usd"
        )

        fig = px.bar(
            ranked,
            x="unreceived_goods_value_usd",
            y="therapeutic_category",
            orientation="h",
            title="Unreceived Goods Value by Category",
            color_discrete_sequence=[
                COLORS["orange"]
            ],
            labels={
                "unreceived_goods_value_usd":
                    "Unreceived Goods Value (USD)",
                "therapeutic_category":
                    "Therapeutic Category",
            },
        )

        fig.update_xaxes(
            tickprefix="$",
            tickformat="~s",
        )

        show_chart(
            fig,
            height=450,
            key="financial_category_unreceived",
        )

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            category,
            names="therapeutic_category",
            values="total_procurement_value_usd",
            hole=0.60,
            title="Procurement Value Distribution",
        )

        fig.update_traces(
            textinfo="percent+label"
        )

        show_chart(
            fig,
            height=430,
            key="financial_procurement_distribution",
        )

    with right:

        ranked = category.sort_values(
            "disrupted_share_pct"
        )

        fig = px.bar(
            ranked,
            x="disrupted_share_pct",
            y="therapeutic_category",
            orientation="h",
            title="Disrupted Shipment Value Share",
            color_discrete_sequence=[
                COLORS["red"]
            ],
            labels={
                "disrupted_share_pct":
                    "Disrupted Value Share (%)",
                "therapeutic_category":
                    "Therapeutic Category",
            },
        )

        fig.update_xaxes(
            range=[0, 100],
            ticksuffix="%",
        )

        show_chart(
            fig,
            height=430,
            key="financial_category_disrupted_share",
        )

    display_table(
        category.round(2)
    )

    download_table(
        category,
        "financial_category_exposure.csv",
        "download_financial_category",
    )


# ==========================================================
# 7. PRODUCT FINANCIAL VULNERABILITY
# ==========================================================

def render_product_exposure(data):

    section("Product Financial Vulnerability")

    top_n = st.select_slider(
        "Number of products to display",
        options=[5, 10, 15, 20],
        value=15,
        key="financial_product_top_n",
    )

    indicators = {
        "Procurement Value":
            "total_procurement_value_usd",

        "Disrupted Shipment Value":
            "disrupted_shipment_value_usd",

        "Unreceived Goods Value":
            "unreceived_goods_value_usd",

        "Freight Cost":
            "total_freight_cost_usd",
    }

    selected = st.selectbox(
        "Select financial exposure indicator",
        options=list(indicators.keys()),
        key="financial_product_indicator",
    )

    column = indicators[selected]

    ranked = data.nlargest(
        top_n,
        column,
    ).sort_values(column)

    fig = px.bar(
        ranked,
        x=column,
        y="product_name",
        color="product_risk_level",
        orientation="h",
        color_discrete_map=RISK_COLORS,
        title=f"Highest Products by {selected}",
        labels={
            column: f"{selected} (USD)",
            "product_name": "Product",
            "product_risk_level": "Risk Level",
        },
        hover_data=[
            "product_id",
            "criticality",
            "product_risk_score",
            "primary_risk_driver",
        ],
    )

    fig.update_xaxes(
        tickprefix="$",
        tickformat="~s",
    )

    show_chart(
        fig,
        height=max(
            450,
            len(ranked) * 30 + 100,
        ),
        key="financial_product_ranking",
    )

    fig = px.scatter(
        data,
        x="product_risk_score",
        y="total_procurement_value_usd",
        size="unreceived_goods_value_usd",
        color="product_risk_level",
        hover_name="product_name",
        color_discrete_map=RISK_COLORS,
        title="Product Risk and Financial Exposure",
        labels={
            "product_risk_score":
                "Composite Product Risk Score",

            "total_procurement_value_usd":
                "Procurement Value (USD)",

            "product_risk_level":
                "Risk Level",
        },
        hover_data=[
            "product_id",
            "criticality",
            "unreceived_goods_value_usd",
        ],
    )

    fig.add_vline(
        x=50,
        line_dash="dash",
        line_color="#94A3B8",
        annotation_text="High-risk threshold",
    )

    fig.update_xaxes(
        range=[0, 100]
    )

    fig.update_yaxes(
        tickprefix="$",
        tickformat="~s",
    )

    show_chart(
        fig,
        height=460,
        key="financial_risk_exposure_scatter",
    )

    st.caption(
        "Bubble size represents unreceived "
        "goods value. The composite risk score "
        "is an illustrative vulnerability index, "
        "not a probability of financial loss."
    )


# ==========================================================
# 8. FINANCIAL RISK REGISTER
# ==========================================================

def render_financial_register(data):

    section("Product Financial Risk Register")

    columns = {
        "product_id": "Product ID",
        "product_name": "Product",
        "therapeutic_category": "Category",
        "criticality": "Criticality",
        "product_risk_score": "Risk Score",
        "product_risk_level": "Risk Level",

        "total_procurement_value_usd":
            "Procurement Value (USD)",

        "disrupted_shipment_value_usd":
            "Disrupted Value (USD)",

        "unreceived_goods_value_usd":
            "Unreceived Value (USD)",

        "total_freight_cost_usd":
            "Freight Cost (USD)",

        "disrupted_value_share_pct":
            "Disrupted Share (%)",

        "recommended_action":
            "Recommended Action",
    }

    register = data[
        list(columns.keys())
    ].rename(
        columns=columns
    ).sort_values(
        "Unreceived Value (USD)",
        ascending=False,
    )

    config = {
        "Risk Score":
            st.column_config.ProgressColumn(
                min_value=0,
                max_value=100,
                format="%.2f",
            ),
    }

    monetary_columns = [
        "Procurement Value (USD)",
        "Disrupted Value (USD)",
        "Unreceived Value (USD)",
        "Freight Cost (USD)",
    ]

    for column in monetary_columns:

        config[column] = (
            st.column_config.NumberColumn(
                format="$%.2f"
            )
        )

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config=config,
    )

    download_table(
        register,
        "product_financial_risk_register.csv",
        "download_financial_risk_register",
    )


# ==========================================================
# 9. ENTERPRISE SCENARIO EXPOSURE
# ==========================================================

def render_scenario_exposure(comparison):

    section("Enterprise Disruption Exposure")

    baseline = comparison[
        comparison["strategy"] == "No Mitigation"
    ].copy()

    ranked = baseline.sort_values(
        "total_economic_impact_usd"
    )

    worst = baseline.nlargest(
        1,
        "total_economic_impact_usd",
    ).iloc[0]

    a, b, c, d = st.columns(4)

    a.metric(
        "Predefined Scenarios",
        number(len(baseline)),
    )

    b.metric(
        "Worst Modeled Impact",
        money(
            worst["total_economic_impact_usd"]
        ),
    )

    c.metric(
        "Worst-Impact Scenario Shortage",
        number(
            worst["final_shortage_units"]
        ),
    )

    d.metric(
        "Worst-Impact Scenario Fulfilment",
        percentage(
            worst["fulfilment_rate_pct"]
        ),
    )

    st.caption(
        f"Highest modeled economic impact: "
        f"{worst['scenario_name']}"
    )

    fig = px.bar(
        ranked,
        x="total_economic_impact_usd",
        y="scenario_name",
        orientation="h",
        title="Baseline Economic Impact by Scenario",
        color_discrete_sequence=[
            COLORS["red"]
        ],
        labels={
            "total_economic_impact_usd":
                "Economic Impact (USD)",
            "scenario_name":
                "Disruption Scenario",
        },
        hover_data=[
            "final_shortage_units",
            "fulfilment_rate_pct",
        ],
    )

    fig.update_xaxes(
        tickprefix="$",
        tickformat="~s",
    )

    show_chart(
        fig,
        height=430,
        key="financial_baseline_scenarios",
    )

    st.caption(
        "Scenarios have different severities, "
        "durations and demand assumptions. "
        "Their impacts are conditional results, "
        "not probability-weighted expected losses."
    )


# ==========================================================
# 10. MITIGATION INVESTMENT ANALYSIS
# ==========================================================

def render_mitigation_analysis(comparison):

    section("Mitigation Investment Intelligence")

    scenario_name = st.selectbox(
        "Select predefined disruption scenario",
        options=sorted(
            comparison["scenario_name"].unique()
        ),
        key="financial_scenario_selector",
    )

    selected = comparison[
        comparison["scenario_name"]
        == scenario_name
    ].copy()

    baseline = selected[
        selected["strategy"] == "No Mitigation"
    ].iloc[0]

    economic_best = selected.sort_values(
        [
            "total_economic_impact_usd",
            "final_shortage_units",
        ]
    ).iloc[0]

    a, b, c, d = st.columns(4)

    a.metric(
        "Baseline Economic Impact",
        money(
            baseline["total_economic_impact_usd"]
        ),
    )

    b.metric(
        "Lowest Economic Impact",
        money(
            economic_best[
                "total_economic_impact_usd"
            ]
        ),
    )

    c.metric(
        "Economic Impact Reduction",
        money(
            economic_best[
                "economic_impact_reduction_usd"
            ]
        ),
    )

    d.metric(
        "Additional Mitigation Cost",
        money(
            economic_best["mitigation_cost_usd"]
        ),
    )

    st.markdown(
        f"**Lowest-cost modeled strategy:** "
        f"{economic_best['strategy']}"
    )

    left, right = st.columns(2)

    with left:

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=selected["strategy"],
                y=selected[
                    "lost_contribution_margin_usd"
                ],
                name="Lost Contribution Margin",
                marker_color=COLORS["navy"],
            )
        )

        fig.add_trace(
            go.Bar(
                x=selected["strategy"],
                y=selected["mitigation_cost_usd"],
                name="Mitigation Cost",
                marker_color=COLORS["teal"],
            )
        )

        fig.update_layout(
            barmode="stack",
            title="Economic Impact Components",
            yaxis_title="Economic Impact (USD)",
        )

        fig.update_yaxes(
            tickprefix="$",
            tickformat="~s",
        )

        fig.update_xaxes(
            tickangle=-20
        )

        show_chart(
            fig,
            height=450,
            key="financial_mitigation_components",
        )

    with right:

        fig = px.bar(
            selected,
            x="strategy",
            y="economic_impact_reduction_usd",
            color="strategy",
            color_discrete_map=STRATEGY_COLORS,
            title="Economic Impact Reduction",
            labels={
                "strategy": "Mitigation Strategy",
                "economic_impact_reduction_usd":
                    "Reduction vs. Baseline (USD)",
            },
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_yaxes(
            tickprefix="$",
            tickformat="~s",
        )

        fig.update_xaxes(
            tickangle=-20
        )

        fig.add_hline(
            y=0,
            line_color="#94A3B8",
        )

        show_chart(
            fig,
            height=450,
            key="financial_mitigation_reduction",
        )

    return selected


# ==========================================================
# 11. MITIGATION RETURN ANALYSIS
# ==========================================================

def render_mitigation_returns(selected):

    section("Mitigation Cost-Benefit Intelligence")

    returns = selected.copy()

    returns["net_benefit_to_cost_pct"] = (
        returns["economic_impact_reduction_usd"]
        .div(
            returns[
                "mitigation_cost_usd"
            ].replace(0, np.nan)
        )
        .mul(100)
    )

    returns["cost_per_recovered_unit_usd"] = (
        returns["mitigation_cost_usd"]
        .div(
            returns[
                "recovered_units"
            ].replace(0, np.nan)
        )
    )

    valid = returns[
        returns["mitigation_cost_usd"] > 0
    ].copy()

    if not valid.empty:

        fig = px.bar(
            valid,
            x="strategy",
            y="net_benefit_to_cost_pct",
            color="strategy",
            color_discrete_map=STRATEGY_COLORS,
            title="Net Benefit Relative to Mitigation Cost",
            labels={
                "strategy": "Mitigation Strategy",
                "net_benefit_to_cost_pct":
                    "Net Benefit-to-Cost (%)",
            },
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_yaxes(
            ticksuffix="%"
        )

        fig.add_hline(
            y=0,
            line_color="#94A3B8",
        )

        show_chart(
            fig,
            height=410,
            key="financial_mitigation_returns",
        )

    else:

        st.info(
            "No positive mitigation expenditure "
            "was recorded for this scenario."
        )

    register = returns[[
        "strategy",
        "mitigation_cost_usd",
        "recovered_units",
        "economic_impact_reduction_usd",
        "net_benefit_to_cost_pct",
        "cost_per_recovered_unit_usd",
    ]].rename(columns={
        "strategy": "Strategy",

        "mitigation_cost_usd":
            "Mitigation Cost (USD)",

        "recovered_units":
            "Recovered Units",

        "economic_impact_reduction_usd":
            "Net Modeled Benefit (USD)",

        "net_benefit_to_cost_pct":
            "Net Benefit-to-Cost (%)",

        "cost_per_recovered_unit_usd":
            "Cost per Recovered Unit (USD)",
    })

    display_table(
        register.round(2)
    )

    download_table(
        register,
        "financial_mitigation_returns.csv",
        "download_financial_returns",
    )

    st.caption(
        "Net benefit-to-cost is calculated as "
        "the reduction in modeled economic "
        "impact divided by additional mitigation "
        "cost. Undefined ratios are left blank. "
        "These are scenario-specific indicators, "
        "not realized investment returns."
    )


# ==========================================================
# 12. EXECUTIVE DECISION MATRIX
# ==========================================================

def calculate_decision_matrix(
    selected,
    continuity_weight,
):

    result = selected.copy()

    impact = result[
        "total_economic_impact_usd"
    ]

    shortage = result[
        "final_shortage_units"
    ]

    critical = result[
        "critical_products_with_shortages"
    ]

    def benefit_score(values):

        minimum = values.min()
        maximum = values.max()

        if np.isclose(maximum, minimum):

            return pd.Series(
                100.0,
                index=values.index,
            )

        return (
            100
            * (maximum - values)
            / (maximum - minimum)
        )

    result["economic_score"] = (
        benefit_score(impact)
    )

    result["shortage_score"] = (
        benefit_score(shortage)
    )

    result["critical_continuity_score"] = (
        benefit_score(critical)
    )

    result["continuity_score"] = (
        0.50 * result["shortage_score"]
        + 0.50 * result[
            "critical_continuity_score"
        ]
    )

    economic_weight = (
        1 - continuity_weight
    )

    result["decision_score"] = (
        economic_weight
        * result["economic_score"]

        + continuity_weight
        * result["continuity_score"]
    )

    result = result.sort_values(
        [
            "decision_score",
            "critical_products_with_shortages",
            "final_shortage_units",
            "total_economic_impact_usd",
        ],
        ascending=[
            False,
            True,
            True,
            True,
        ],
    ).reset_index(drop=True)

    result["decision_rank"] = (
        result.index + 1
    )

    return result


def render_decision_matrix(selected):

    section("Executive Decision Support Matrix")

    continuity_pct = st.slider(
        "Supply continuity priority (%)",
        min_value=0,
        max_value=100,
        value=50,
        step=5,
        key="financial_continuity_weight",
        help=(
            "Adjust the relative importance "
            "of supply continuity versus "
            "economic efficiency."
        ),
    )

    continuity_weight = (
        continuity_pct / 100
    )

    economic_pct = (
        100 - continuity_pct
    )

    left, right = st.columns(2)

    left.metric(
        "Economic Efficiency Weight",
        f"{economic_pct}%",
    )

    right.metric(
        "Supply Continuity Weight",
        f"{continuity_pct}%",
    )

    matrix = calculate_decision_matrix(
        selected,
        continuity_weight,
    )

    best = matrix.iloc[0]

    st.success(
        "Highest-ranked modeled strategy: "
        f"{best['strategy']}"
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Decision Score",
        f"{best['decision_score']:.2f}/100",
    )

    b.metric(
        "Economic Impact",
        money(
            best["total_economic_impact_usd"]
        ),
    )

    c.metric(
        "Demand Fulfilment",
        percentage(
            best["fulfilment_rate_pct"]
        ),
    )

    d.metric(
        "Critical Products with Shortages",
        number(
            best[
                "critical_products_with_shortages"
            ]
        ),
    )

    fig = px.bar(
        matrix.sort_values("decision_score"),
        x="decision_score",
        y="strategy",
        color="strategy",
        orientation="h",
        color_discrete_map=STRATEGY_COLORS,
        title="Weighted Mitigation Decision Scores",
        labels={
            "decision_score": "Decision Score",
            "strategy": "Mitigation Strategy",
        },
    )

    fig.update_xaxes(
        range=[0, 100]
    )

    fig.update_layout(
        showlegend=False
    )

    show_chart(
        fig,
        height=370,
        key="financial_decision_scores",
    )

    register = matrix[[
        "decision_rank",
        "strategy",
        "economic_score",
        "continuity_score",
        "decision_score",
        "total_economic_impact_usd",
        "final_shortage_units",
        "critical_products_with_shortages",
    ]].rename(columns={
        "decision_rank": "Rank",
        "strategy": "Strategy",
        "economic_score": "Economic Score",
        "continuity_score": "Continuity Score",
        "decision_score": "Decision Score",

        "total_economic_impact_usd":
            "Economic Impact (USD)",

        "final_shortage_units":
            "Remaining Shortage",

        "critical_products_with_shortages":
            "Critical Products with Shortages",
    })

    st.dataframe(
        register.round(2),
        hide_index=True,
        use_container_width=True,
        column_config={
            "Decision Score":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f",
                ),
        },
    )

    export = matrix.copy()

    export["economic_weight"] = (
        economic_pct / 100
    )

    export["continuity_weight"] = (
        continuity_weight
    )

    download_table(
        export,
        "financial_executive_decision_matrix.csv",
        "download_financial_decision_matrix",
    )

    with st.expander(
        "Decision scoring methodology"
    ):

        st.markdown(
            """
The decision matrix uses an illustrative
multi-criteria decision analysis framework.

**Economic score**

Lower total economic impact receives a
higher normalized score.

**Continuity score**

- 50% remaining shortage score.
- 50% critical-product shortage score.

**Composite decision score**

Economic efficiency and supply continuity
scores are combined using the selected
management weights.

Scores are normalized from 0 to 100 within
the four strategies for the selected scenario.

Where all strategies have identical values,
the criterion receives an equal score of 100.

Scores are relative rankings and are not
probabilities, financial returns or evidence
of global optimality.
            """
        )


# ==========================================================
# 13. SCENARIO RECOMMENDATION REGISTER
# ==========================================================

def render_scenario_recommendations(data):

    section("Enterprise Mitigation Recommendations")

    register = data.rename(columns={
        "scenario_name": "Scenario",

        "lowest_cost_strategy":
            "Economic Priority Strategy",

        "lowest_economic_impact_usd":
            "Lowest Economic Impact (USD)",

        "continuity_priority_strategy":
            "Continuity Priority Strategy",

        "continuity_fulfilment_rate_pct":
            "Continuity Fulfilment (%)",

        "continuity_shortage_units":
            "Continuity Shortage Units",

        "continuity_critical_products_with_shortages":
            "Critical Products with Shortages",

        "continuity_economic_impact_usd":
            "Continuity Economic Impact (USD)",
    })

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Continuity Fulfilment (%)":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f%%",
                ),

            "Lowest Economic Impact (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),

            "Continuity Economic Impact (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),
        },
    )

    download_table(
        register,
        "enterprise_mitigation_recommendations.csv",
        "download_enterprise_mitigation",
    )

    st.caption(
        "These recommendations reproduce the "
        "predefined Stage 05 economic and "
        "continuity optimization criteria. "
        "They are separate from the interactive "
        "weighted decision matrix."
    )


# ==========================================================
# 14. EXECUTIVE MANAGEMENT PRIORITIES
# ==========================================================

def render_management_priorities(data):

    section("Executive Financial Review Priorities")

    highest_procurement = data.nlargest(
        1,
        "total_procurement_value_usd",
    ).iloc[0]

    highest_disruption = data.nlargest(
        1,
        "disrupted_shipment_value_usd",
    ).iloc[0]

    highest_unreceived = data.nlargest(
        1,
        "unreceived_goods_value_usd",
    ).iloc[0]

    highest_risk = data.nlargest(
        1,
        "product_risk_score",
    ).iloc[0]

    priorities = pd.DataFrame([
        {
            "Review Area":
                "Procurement Concentration",

            "Product":
                highest_procurement["product_name"],

            "Evidence":
                money(
                    highest_procurement[
                        "total_procurement_value_usd"
                    ]
                ),

            "Management Action":
                "Review contractual exposure "
                "and sourcing diversification.",
        },

        {
            "Review Area":
                "Disrupted Shipment Exposure",

            "Product":
                highest_disruption["product_name"],

            "Evidence":
                money(
                    highest_disruption[
                        "disrupted_shipment_value_usd"
                    ]
                ),

            "Management Action":
                "Investigate disruption drivers "
                "and logistics resilience.",
        },

        {
            "Review Area":
                "Unreceived Goods Exposure",

            "Product":
                highest_unreceived["product_name"],

            "Evidence":
                money(
                    highest_unreceived[
                        "unreceived_goods_value_usd"
                    ]
                ),

            "Management Action":
                "Reconcile delivery shortfalls "
                "and contractual remedies.",
        },

        {
            "Review Area":
                "Composite Product Vulnerability",

            "Product":
                highest_risk["product_name"],

            "Evidence":
                f"{highest_risk['product_risk_score']:.2f}/100",

            "Management Action":
                highest_risk["recommended_action"],
        },
    ])

    display_table(priorities)

    download_table(
        priorities,
        "executive_financial_priorities.csv",
        "download_executive_financial_priorities",
    )


# ==========================================================
# 15. FINANCIAL EXPOSURE TAB
# ==========================================================

def render_exposure_tab(financial):

    filtered = filter_financial(
        financial
    )

    if filtered.empty:

        st.warning(
            "No products match the selected filters."
        )

        return

    render_financial_overview(filtered)

    render_category_exposure(filtered)

    render_product_exposure(filtered)

    render_financial_register(filtered)

    render_management_priorities(filtered)


# ==========================================================
# 16. DECISION INTELLIGENCE TAB
# ==========================================================

def render_decision_tab(
    comparison,
    recommendations,
):

    render_scenario_exposure(
        comparison
    )

    selected = render_mitigation_analysis(
        comparison
    )

    render_mitigation_returns(
        selected
    )

    render_decision_matrix(
        selected
    )

    render_scenario_recommendations(
        recommendations
    )


# ==========================================================
# 17. MAIN FINANCIAL DASHBOARD
# ==========================================================

def render():

    header(
        "Financial & Decision Intelligence",
        "Financial exposure assessment, "
        "mitigation economics and executive "
        "multi-criteria decision support.",
    )

    financial, comparison, recommendations = (
        load_data()
    )

    exposure_tab, decision_tab = st.tabs([
        "Financial Exposure",
        "Decision Intelligence",
    ])

    with exposure_tab:

        render_exposure_tab(
            financial
        )

    with decision_tab:

        render_decision_tab(
            comparison,
            recommendations,
        )

    st.warning(
        "All financial and decision-support "
        "results are based on synthetic data "
        "and illustrative simulation assumptions. "
        "They are not audited financial "
        "statements, realized losses or "
        "validated investment recommendations."
    )


# ==========================================================
# END OF MODULE
# ==========================================================
