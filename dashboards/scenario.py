
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Disruption Scenario Laboratory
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
    query,
    money,
    number,
    percentage,
    header,
    section,
    show_chart,
    download_table,
    display_table,
)

from simulation.disruption_engine import (
    DisruptionScenario,
    DEFAULT_SCENARIOS,
    STRATEGIES,
    simulate_disruption,
    summarize_simulation,
)


# ==========================================================
# 1. SIMULATION CONFIGURATION
# ==========================================================

STRATEGY_COLORS = {
    "No Mitigation": "#DC2626",
    "Alternative Sourcing": "#D4A017",
    "Emergency Procurement": "#168B91",
    "Combined Response": "#16A34A",
}

SESSION_KEY = "scenario_results"


# ==========================================================
# 2. LOAD SIMULATION DATA
# ==========================================================

def load_data():

    products = query(
        """
        SELECT
            p.*,
            i.closing_stock_units,
            i.days_of_inventory
        FROM products AS p
        INNER JOIN vw_latest_inventory AS i
            ON p.product_id = i.product_id
        """
    )

    contracts = query(
        "SELECT * FROM supply_contracts"
    )

    suppliers = query(
        "SELECT * FROM suppliers"
    )

    countries = query(
        """
        SELECT
            country_code,
            country_name
        FROM countries
        ORDER BY country_name
        """
    )

    return products, contracts, suppliers, countries


# ==========================================================
# 3. EXECUTE ALL MITIGATION STRATEGIES
# ==========================================================

def run_scenario(
    products,
    contracts,
    suppliers,
    scenario,
):

    summaries = []
    details = []

    for strategy in STRATEGIES:

        result = simulate_disruption(
            products=products,
            contracts=contracts,
            suppliers=suppliers,
            scenario=scenario,
            strategy=strategy,
        )

        summary = summarize_simulation(
            result
        )

        summaries.append(summary)
        details.append(result)

    summary_df = pd.DataFrame(
        summaries
    )

    detail_df = pd.concat(
        details,
        ignore_index=True,
    )

    baseline = summary_df[
        summary_df["strategy"] == "No Mitigation"
    ].iloc[0]

    summary_df["shortage_reduction_units"] = (
        baseline["final_shortage_units"]
        - summary_df["final_shortage_units"]
    )

    summary_df["economic_impact_reduction_usd"] = (
        baseline["total_economic_impact_usd"]
        - summary_df["total_economic_impact_usd"]
    ).round(2)

    summary_df["fulfilment_improvement_pp"] = (
        summary_df["fulfilment_rate_pct"]
        - baseline["fulfilment_rate_pct"]
    ).round(2)

    return summary_df, detail_df


# ==========================================================
# 4. SCENARIO CONFIGURATION FORM
# ==========================================================

def render_configuration(countries):

    section("Disruption Scenario Configuration")

    presets = {
        scenario.name: scenario
        for scenario in DEFAULT_SCENARIOS
    }

    preset_name = st.selectbox(
        "Select scenario template",
        options=[
            "Custom Scenario",
            *presets.keys(),
        ],
        key="scenario_preset",
    )

    preset = presets.get(
        preset_name,
        DisruptionScenario(
            name="Custom Scenario",
            country_code="ALL",
            severity=0.30,
            duration_days=30,
            demand_surge=0.10,
        ),
    )

    country_options = {
        "ALL": "Global — All Supplier Countries"
    }

    country_options.update(
        countries.set_index(
            "country_code"
        )["country_name"].to_dict()
    )

    country_codes = list(
        country_options.keys()
    )

    default_index = country_codes.index(
        preset.country_code
    )

    # Changing the template creates a fresh form
    # with the corresponding preset defaults.

    with st.form(
        key=f"scenario_form_{preset_name}"
    ):

        left, right = st.columns(2)

        with left:

            scenario_name = st.text_input(
                "Scenario name",
                value=preset.name,
            )

            country_code = st.selectbox(
                "Affected geographic location",
                options=country_codes,
                index=default_index,
                format_func=lambda code:
                    country_options[code],
            )

            severity_pct = st.slider(
                "Supply disruption severity (%)",
                min_value=0,
                max_value=100,
                value=int(
                    round(preset.severity * 100)
                ),
                step=1,
                help=(
                    "Percentage reduction in supply "
                    "from the affected location."
                ),
            )

        with right:

            duration_days = st.slider(
                "Disruption duration (days)",
                min_value=1,
                max_value=365,
                value=int(preset.duration_days),
                step=1,
            )

            demand_surge_pct = st.slider(
                "Additional demand surge (%)",
                min_value=0,
                max_value=200,
                value=int(
                    round(
                        preset.demand_surge * 100
                    )
                ),
                step=1,
                help=(
                    "Additional demand relative "
                    "to the baseline demand."
                ),
            )

            st.caption(
                "All four mitigation strategies "
                "will be evaluated under identical "
                "scenario assumptions."
            )

        submitted = st.form_submit_button(
            "Run Disruption Simulation",
            type="primary",
            use_container_width=True,
        )

    if submitted:

        return DisruptionScenario(
            name=(
                scenario_name.strip()
                or "Custom Scenario"
            ),
            country_code=country_code,
            severity=severity_pct / 100,
            duration_days=duration_days,
            demand_surge=demand_surge_pct / 100,
        )

    return None


# ==========================================================
# 5. SIMULATION ASSUMPTIONS
# ==========================================================

def render_assumptions():

    with st.expander(
        "Simulation methodology and assumptions"
    ):

        st.markdown(
            """
### Scenario assumptions

- Baseline supply is assumed to match baseline
  demand before disruption.
- Demand is scaled according to the selected
  disruption duration.
- Geographic supply loss is estimated using
  contractual supplier allocation shares.
- Latest synthetic closing inventory is
  available to absorb shortages.
- Alternative sourcing is limited by the
  modeled unaffected sourcing availability.
- Emergency procurement recovers a proportion
  of the remaining shortage.

### Mitigation assumptions

| Strategy | Alternative recovery | Emergency recovery |
|---|---:|---:|
| No Mitigation | 0% | 0% |
| Alternative Sourcing | 50% | 0% |
| Emergency Procurement | 0% | 60% |
| Combined Response | 50% | 60% |

Alternative sourcing applies an illustrative
20% procurement premium. Emergency procurement
applies an illustrative 45% premium.

These recovery assumptions are not guaranteed
supplier capacity commitments.

### Financial methodology

Total economic impact is calculated as lost
contribution margin plus additional mitigation
costs.

Revenue exposure is reported separately and
is not added again to total economic impact.

All assumptions and results are hypothetical
and based on synthetic data.
            """
        )


# ==========================================================
# 6. SCENARIO RESULTS OVERVIEW
# ==========================================================

def render_overview(
    summary,
    scenario,
    countries,
):

    section("Scenario Impact Overview")

    country_names = countries.set_index(
        "country_code"
    )["country_name"].to_dict()

    country_name = country_names.get(
        scenario.country_code,
        "Global — All Countries",
    )

    st.subheader(
        scenario.name
    )

    st.caption(
        f"Affected location: {country_name} | "
        f"Severity: {scenario.severity * 100:.0f}% | "
        f"Duration: {scenario.duration_days} days | "
        f"Demand surge: "
        f"{scenario.demand_surge * 100:.0f}%"
    )

    baseline = summary[
        summary["strategy"] == "No Mitigation"
    ].iloc[0]

    a, b, c, d = st.columns(4)

    a.metric(
        "Scenario Demand",
        number(
            baseline["scenario_demand_units"]
        ),
    )

    b.metric(
        "Estimated Supply Loss",
        number(
            baseline["supply_loss_units"]
        ),
    )

    c.metric(
        "Baseline Shortage",
        number(
            baseline["final_shortage_units"]
        ),
    )

    d.metric(
        "Baseline Economic Impact",
        money(
            baseline["total_economic_impact_usd"]
        ),
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Affected Products",
        number(
            baseline["affected_products"]
        ),
    )

    b.metric(
        "Products with Shortages",
        number(
            baseline["products_with_shortages"]
        ),
    )

    c.metric(
        "Critical Products with Shortages",
        number(
            baseline[
                "critical_products_with_shortages"
            ]
        ),
    )

    d.metric(
        "Baseline Fulfilment",
        percentage(
            baseline["fulfilment_rate_pct"]
        ),
    )


# ==========================================================
# 7. STRATEGY RECOMMENDATIONS
# ==========================================================

def render_recommendations(summary):

    section("Mitigation Decision Intelligence")

    economic_best = summary.sort_values(
        [
            "total_economic_impact_usd",
            "final_shortage_units",
        ]
    ).iloc[0]

    continuity_best = summary.sort_values(
        [
            "critical_products_with_shortages",
            "final_shortage_units",
            "total_economic_impact_usd",
        ]
    ).iloc[0]

    left, right = st.columns(2)

    with left:

        st.markdown(
            "#### Economic Efficiency Priority"
        )

        st.success(
            economic_best["strategy"]
        )

        st.metric(
            "Lowest Economic Impact",
            money(
                economic_best[
                    "total_economic_impact_usd"
                ]
            ),
        )

        st.metric(
            "Economic Impact Reduction",
            money(
                economic_best[
                    "economic_impact_reduction_usd"
                ]
            ),
        )

        st.caption(
            "Selected by minimizing total "
            "modeled economic impact."
        )

    with right:

        st.markdown(
            "#### Supply Continuity Priority"
        )

        st.success(
            continuity_best["strategy"]
        )

        st.metric(
            "Expected Scenario Fulfilment",
            percentage(
                continuity_best[
                    "fulfilment_rate_pct"
                ]
            ),
        )

        st.metric(
            "Remaining Shortage",
            number(
                continuity_best[
                    "final_shortage_units"
                ]
            ),
        )

        st.caption(
            "Selected by prioritizing fewer "
            "critical products with shortages, "
            "then lower total shortage units "
            "and economic impact."
        )

    st.info(
        "The preferred strategy depends on "
        "management objectives. These results "
        "compare only the four modeled strategies "
        "and do not establish global optimality."
    )


# ==========================================================
# 8. OPERATIONAL STRATEGY COMPARISON
# ==========================================================

def render_operational_comparison(summary):

    section("Operational Strategy Comparison")

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            summary,
            x="strategy",
            y="final_shortage_units",
            color="strategy",
            color_discrete_map=STRATEGY_COLORS,
            title="Remaining Shortage by Strategy",
            labels={
                "strategy": "Mitigation Strategy",
                "final_shortage_units":
                    "Shortage Units",
            },
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_xaxes(
            tickangle=-20
        )

        show_chart(
            fig,
            height=420,
            key="scenario_shortage_comparison",
        )

    with right:

        fig = px.bar(
            summary,
            x="strategy",
            y="fulfilment_rate_pct",
            color="strategy",
            color_discrete_map=STRATEGY_COLORS,
            title="Demand Fulfilment by Strategy",
            labels={
                "strategy": "Mitigation Strategy",
                "fulfilment_rate_pct":
                    "Fulfilment Rate (%)",
            },
        )

        fig.update_yaxes(
            range=[0, 105],
            ticksuffix="%",
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_xaxes(
            tickangle=-20
        )

        show_chart(
            fig,
            height=420,
            key="scenario_fulfilment_comparison",
        )

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            summary,
            x="strategy",
            y="recovered_units",
            color="strategy",
            color_discrete_map=STRATEGY_COLORS,
            title="Recovered Supply Units",
            labels={
                "strategy": "Mitigation Strategy",
                "recovered_units":
                    "Recovered Units",
            },
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_xaxes(
            tickangle=-20
        )

        show_chart(
            fig,
            height=420,
            key="scenario_recovery_comparison",
        )

    with right:

        fig = px.bar(
            summary,
            x="strategy",
            y="critical_products_with_shortages",
            color="strategy",
            color_discrete_map=STRATEGY_COLORS,
            title="Critical Products with Shortages",
            labels={
                "strategy": "Mitigation Strategy",
                "critical_products_with_shortages":
                    "Critical Products",
            },
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_xaxes(
            tickangle=-20
        )

        show_chart(
            fig,
            height=420,
            key="scenario_critical_shortages",
        )


# ==========================================================
# 9. FINANCIAL STRATEGY COMPARISON
# ==========================================================

def render_financial_comparison(summary):

    section("Financial Impact Intelligence")

    left, right = st.columns(2)

    with left:

        fig = go.Figure()

        fig.add_trace(
            go.Bar(
                x=summary["strategy"],
                y=summary[
                    "lost_contribution_margin_usd"
                ],
                name="Lost Contribution Margin",
                marker_color=COLORS["navy"],
            )
        )

        fig.add_trace(
            go.Bar(
                x=summary["strategy"],
                y=summary["mitigation_cost_usd"],
                name="Mitigation Cost",
                marker_color=COLORS["teal"],
            )
        )

        fig.update_layout(
            barmode="stack",
            title="Total Economic Impact Components",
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
            height=440,
            key="scenario_economic_components",
        )

    with right:

        fig = px.bar(
            summary,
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

        fig.update_yaxes(
            tickprefix="$",
            tickformat="~s",
        )

        fig.update_layout(
            showlegend=False
        )

        fig.update_xaxes(
            tickangle=-20
        )

        fig.add_hline(
            y=0,
            line_color="#64748B",
        )

        show_chart(
            fig,
            height=440,
            key="scenario_economic_reduction",
        )

    fig = px.scatter(
        summary,
        x="mitigation_cost_usd",
        y="fulfilment_rate_pct",
        color="strategy",
        size="total_economic_impact_usd",
        hover_name="strategy",
        color_discrete_map=STRATEGY_COLORS,
        size_max=55,
        title="Cost and Supply Continuity Trade-Off",
        labels={
            "mitigation_cost_usd":
                "Additional Mitigation Cost (USD)",
            "fulfilment_rate_pct":
                "Demand Fulfilment (%)",
            "strategy":
                "Mitigation Strategy",
        },
        hover_data=[
            "final_shortage_units",
            "total_economic_impact_usd",
        ],
    )

    fig.update_xaxes(
        tickprefix="$",
        tickformat="~s",
    )

    fig.update_yaxes(
        ticksuffix="%",
        range=[0, 105],
    )

    show_chart(
        fig,
        height=430,
        key="scenario_cost_continuity_tradeoff",
    )

    st.caption(
        "Bubble size represents total economic "
        "impact. A negative impact reduction "
        "indicates a strategy that costs more "
        "than the no-mitigation baseline."
    )


# ==========================================================
# 10. STRATEGY COMPARISON REGISTER
# ==========================================================

def render_strategy_register(summary):

    section("Mitigation Strategy Comparison Register")

    columns = {
        "strategy": "Strategy",
        "final_shortage_units":
            "Remaining Shortage",
        "recovered_units":
            "Recovered Units",
        "fulfilment_rate_pct":
            "Fulfilment (%)",
        "critical_products_with_shortages":
            "Critical Products with Shortages",
        "revenue_exposure_usd":
            "Revenue Exposure (USD)",
        "mitigation_cost_usd":
            "Mitigation Cost (USD)",
        "total_economic_impact_usd":
            "Economic Impact (USD)",
        "economic_impact_reduction_usd":
            "Impact Reduction (USD)",
    }

    register = summary[
        list(columns.keys())
    ].rename(
        columns=columns
    )

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Fulfilment (%)":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f%%",
                ),

            "Economic Impact (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),

            "Mitigation Cost (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),

            "Impact Reduction (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),

            "Revenue Exposure (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),
        },
    )

    download_table(
        summary,
        "scenario_strategy_comparison.csv",
        "download_scenario_strategy_comparison",
    )


# ==========================================================
# 11. PRODUCT-LEVEL SIMULATION INTELLIGENCE
# ==========================================================

def render_product_analysis(
    summary,
    details,
):

    section("Product-Level Disruption Intelligence")

    selected_strategy = st.selectbox(
        "Select mitigation strategy",
        options=summary["strategy"].tolist(),
        key="scenario_product_strategy",
    )

    selected = summary[
        summary["strategy"] == selected_strategy
    ].iloc[0]

    products = details[
        details["strategy"] == selected_strategy
    ].copy()

    a, b, c, d = st.columns(4)

    a.metric(
        "Remaining Shortage",
        number(
            selected["final_shortage_units"]
        ),
    )

    b.metric(
        "Demand Fulfilment",
        percentage(
            selected["fulfilment_rate_pct"]
        ),
    )

    c.metric(
        "Economic Impact",
        money(
            selected["total_economic_impact_usd"]
        ),
    )

    d.metric(
        "Mitigation Cost",
        money(
            selected["mitigation_cost_usd"]
        ),
    )

    left, right = st.columns(2)

    categories = left.multiselect(
        "Therapeutic category",
        options=sorted(
            products[
                "therapeutic_category"
            ].unique()
        ),
        key="scenario_category_filter",
    )

    criticalities = right.multiselect(
        "Product criticality",
        options=sorted(
            products["criticality"].unique()
        ),
        key="scenario_criticality_filter",
    )

    if categories:

        products = products[
            products["therapeutic_category"]
            .isin(categories)
        ]

    if criticalities:

        products = products[
            products["criticality"]
            .isin(criticalities)
        ]

    shortage_only = st.checkbox(
        "Show only products with shortages",
        value=False,
        key="scenario_shortage_only",
    )

    if shortage_only:

        products = products[
            products["final_shortage_units"] > 0
        ]

    if products.empty:

        st.warning(
            "No products match the selected filters."
        )

        return

    ranked = products.nlargest(
        15,
        "final_shortage_units",
    ).sort_values(
        "final_shortage_units"
    )

    fig = px.bar(
        ranked,
        x="final_shortage_units",
        y="product_name",
        color="criticality",
        orientation="h",
        title="Top Products by Remaining Shortage",
        labels={
            "final_shortage_units":
                "Remaining Shortage Units",
            "product_name": "Product",
            "criticality": "Criticality",
        },
        hover_data=[
            "product_id",
            "fulfilment_rate_pct",
            "total_economic_impact_usd",
        ],
    )

    show_chart(
        fig,
        height=550,
        key="scenario_product_shortage_ranking",
    )

    left, right = st.columns(2)

    with left:

        category_summary = (
            products.groupby(
                "therapeutic_category",
                as_index=False,
            )["final_shortage_units"]
            .sum()
            .sort_values(
                "final_shortage_units"
            )
        )

        fig = px.bar(
            category_summary,
            x="final_shortage_units",
            y="therapeutic_category",
            orientation="h",
            title="Shortages by Therapeutic Category",
            color_discrete_sequence=[
                COLORS["orange"]
            ],
            labels={
                "final_shortage_units":
                    "Shortage Units",
                "therapeutic_category":
                    "Therapeutic Category",
            },
        )

        show_chart(
            fig,
            height=430,
            key="scenario_category_shortages",
        )

    with right:

        category_impact = (
            products.groupby(
                "therapeutic_category",
                as_index=False,
            )["total_economic_impact_usd"]
            .sum()
            .sort_values(
                "total_economic_impact_usd"
            )
        )

        fig = px.bar(
            category_impact,
            x="total_economic_impact_usd",
            y="therapeutic_category",
            orientation="h",
            title="Economic Impact by Category",
            color_discrete_sequence=[
                COLORS["teal"]
            ],
            labels={
                "total_economic_impact_usd":
                    "Economic Impact (USD)",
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
            height=430,
            key="scenario_category_impact",
        )

    section("Product-Level Simulation Register")

    columns = {
        "product_id": "Product ID",
        "product_name": "Product",
        "criticality": "Criticality",
        "scenario_demand_units": "Demand",
        "supply_loss_units": "Supply Loss",
        "total_recovered_units": "Recovered Units",
        "final_shortage_units": "Remaining Shortage",
        "fulfilment_rate_pct": "Fulfilment (%)",
        "total_economic_impact_usd":
            "Economic Impact (USD)",
        "response_priority": "Response Priority",
    }

    register = products[
        list(columns.keys())
    ].rename(
        columns=columns
    ).sort_values(
        "Remaining Shortage",
        ascending=False,
    )

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Fulfilment (%)":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=100,
                    format="%.2f%%",
                ),

            "Economic Impact (USD)":
                st.column_config.NumberColumn(
                    format="$%.2f"
                ),
        },
    )

    download_table(
        products,
        "scenario_filtered_product_results.csv",
        "download_scenario_product_results",
    )


# ==========================================================
# 12. EXPORT COMPLETE SIMULATION RESULTS
# ==========================================================

def render_exports(
    summary,
    details,
):

    section("Simulation Results Export")

    left, right = st.columns(2)

    with left:

        download_table(
            summary,
            "chenqo_scenario_summary.csv",
            "download_complete_scenario_summary",
        )

    with right:

        download_table(
            details,
            "chenqo_scenario_product_details.csv",
            "download_complete_scenario_details",
        )

    st.caption(
        "Exports contain the most recently "
        "executed scenario. Original analytical "
        "files and database records are unchanged."
    )


# ==========================================================
# 13. MAIN SCENARIO LABORATORY
# ==========================================================

def render():

    header(
        "Disruption Scenario Laboratory",
        "Interactive disruption simulation, "
        "financial impact assessment and "
        "mitigation strategy evaluation.",
    )

    products, contracts, suppliers, countries = (
        load_data()
    )

    scenario = render_configuration(
        countries
    )

    render_assumptions()

    if scenario is not None:

        with st.spinner(
            "Evaluating all mitigation strategies..."
        ):

            try:

                summary, details = run_scenario(
                    products,
                    contracts,
                    suppliers,
                    scenario,
                )

                st.session_state[SESSION_KEY] = {
                    "scenario": scenario,
                    "summary": summary,
                    "details": details,
                }

                st.success(
                    "Simulation completed successfully."
                )

            except Exception as error:

                st.error(
                    f"Simulation failed: {error}"
                )

                return

    if SESSION_KEY not in st.session_state:

        st.info(
            "Configure a disruption scenario "
            "and click Run Disruption Simulation "
            "to generate operational and "
            "financial results."
        )

        return

    results = st.session_state[
        SESSION_KEY
    ]

    if st.button(
        "Clear Simulation Results",
        key="clear_scenario_results",
    ):

        st.session_state.pop(
            SESSION_KEY,
            None,
        )

        st.rerun()

    active_scenario = results[
        "scenario"
    ]

    summary = results["summary"]

    details = results["details"]

    st.caption(
        "The results below correspond to the "
        "last successfully executed scenario."
    )

    render_overview(
        summary,
        active_scenario,
        countries,
    )

    render_recommendations(summary)

    render_operational_comparison(summary)

    render_financial_comparison(summary)

    render_strategy_register(summary)

    render_product_analysis(
        summary,
        details,
    )

    render_exports(
        summary,
        details,
    )

    st.warning(
        "This laboratory is a synthetic-data "
        "research prototype. Simulated outcomes "
        "are conditional on illustrative "
        "assumptions and are not validated "
        "operational forecasts or procurement "
        "recommendations."
    )


# ==========================================================
# END OF MODULE
# ==========================================================
