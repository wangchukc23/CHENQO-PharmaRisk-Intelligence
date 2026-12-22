
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE

Pharmaceutical Supply Chain Risk Intelligence
and Decision Support Platform

Version: 1.0
Turning Data into Tomorrow
============================================================
"""

from pathlib import Path

import streamlit as st


# ==========================================================
# 1. APPLICATION CONFIGURATION
# ==========================================================

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="CHENQO PharmaRisk Intelligence",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================================
# 2. DASHBOARD MODULES
# ==========================================================

from dashboards.common import header

from dashboards import executive
from dashboards import global_risk
from dashboards import supplier
from dashboards import scenario
from dashboards import predictive
from dashboards import financial


# ==========================================================
# 3. PROFESSIONAL STYLESHEET
# ==========================================================

css_path = (
    ROOT
    / "assets"
    / "styles"
    / "dashboard.css"
)

if css_path.is_file():

    st.html(
        f"<style>"
        f"{css_path.read_text(encoding='utf-8')}"
        f"</style>"
    )

else:

    st.warning(
        "Application stylesheet was not found."
    )


# ==========================================================
# 4. REQUIRED ANALYTICAL FILES
# ==========================================================

REQUIRED_FILES = [

    "database/pharmarisk.duckdb",

    "data/processed/executive_kpis.csv",

    "data/processed/dataset_summary.json",

    "data/processed/database_summary.json",

    "data/processed/risk_assessment_summary.json",

    "data/processed/simulation_summary.json",

    "data/processed/ml_model_summary.json",

    "data/processed/supplier_risk_assessment.csv",

    "data/processed/product_risk_assessment.csv",

    "data/processed/country_risk_assessment.csv",

    "data/processed/risk_distribution.csv",

    "data/processed/risk_dimension_analysis.csv",

    "data/processed/simulation_strategy_comparison.csv",

    "data/processed/ml_shipment_predictions.csv",

    "data/processed/data_validation_report.csv",

    "data/processed/database_validation.csv",

    "data/processed/risk_validation_report.csv",

    "data/processed/simulation_validation_report.csv",
    
    "data/processed/ml_validation_report.csv",
    
    "data/processed/ml_model_performance.csv",
    
    "data/processed/ml_feature_importance.csv",
    
    "data/processed/ml_roc_curves.csv",
    
    "data/processed/ml_precision_recall_curves.csv",
    
    "data/processed/ml_calibration_curves.csv",
    
    "data/processed/ml_review_capacity.csv",
    
    "data/processed/ml_risk_distribution.csv",
    
    "data/processed/ml_data_partitions.csv",
    
    "data/processed/simulation_strategy_comparison.csv",

    "data/processed/simulation_recommendations.csv",

    "data/processed/product_risk_assessment.csv",
    
]

missing_files = [

    filename

    for filename in REQUIRED_FILES

    if not (ROOT / filename).is_file()

]

if missing_files:

    st.error(
        "Required analytical files are missing."
    )

    for filename in missing_files:

        st.code(filename)

    st.stop()


# ==========================================================
# 5. APPLICATION NAVIGATION
# ==========================================================

PAGES = [

    "Executive Command Center",

    "Global Risk Intelligence",

    "Supplier & Product Intelligence",

    "Disruption Scenario Laboratory",

    "Predictive Intelligence",

    "Financial & Decision Intelligence",

]


# ==========================================================
# 6. SIDEBAR AND CORPORATE BRANDING
# ==========================================================

with st.sidebar:

    st.html(
        '<div class="brand-panel">'
        '<div class="brand-name">CHENQO</div>'
        '<div class="brand-subtitle">'
        'PHARMARISK INTELLIGENCE'
        '</div>'
        '<div class="brand-tagline">'
        'Turning Data into Tomorrow'
        '</div>'
        '</div>'
    )

    st.divider()

    st.caption(
        "INTELLIGENCE WORKSPACE"
    )

    selected_page = st.radio(
        label="Navigation",
        options=PAGES,
        label_visibility="collapsed",
        key="main_navigation",
    )

    st.divider()

    st.html(
        '<div class="status-panel">'
        '● ANALYTICAL FILES AVAILABLE'
        '</div>'
    )

    st.caption(
        "Application Version: 1.0"
    )

    st.caption(
        "Data Classification: Synthetic"
    )

    if st.button(
        "Refresh Analytical Data",
        use_container_width=True,
    ):

        st.cache_data.clear()

        st.session_state.pop(
            "scenario_results",
            None,
        )

        st.rerun()

    st.divider()

    st.caption(
        "Pharmaceutical Supply Chain "
        "Risk Intelligence and Decision Support"
    )



# ==========================================================
# 7. DASHBOARD ROUTING
# ==========================================================

if selected_page == "Executive Command Center":

    executive.render()

elif selected_page == "Global Risk Intelligence":

    global_risk.render()

elif selected_page == "Supplier & Product Intelligence":

    supplier.render()

elif selected_page == "Disruption Scenario Laboratory":

    scenario.render()

elif selected_page == "Predictive Intelligence":

    predictive.render()

elif selected_page == "Financial & Decision Intelligence":

    financial.render()

else:

    st.error(
        "The selected analytical module "
        "could not be identified."
    )
# ==========================================================
# END OF APPLICATION
# ==========================================================
