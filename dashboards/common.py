
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Shared Dashboard Utilities
Version: 1.0
Turning Data into Tomorrow
============================================================

Purpose:
    Centralized data access, formatting, visualization,
    caching and reusable dashboard components.
"""

from pathlib import Path
from html import escape
import json

import duckdb
import pandas as pd
import streamlit as st
import plotly.graph_objects as go


# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data" / "processed"

DB = ROOT / "database" / "pharmarisk.duckdb"


# ==========================================================
# 2. CORPORATE DESIGN SYSTEM
# ==========================================================

COLORS = {
    "navy": "#102B40",
    "teal": "#168B91",
    "mint": "#2DD4BF",
    "green": "#16A34A",
    "amber": "#D4A017",
    "orange": "#EA580C",
    "red": "#DC2626",
    "gray": "#64748B",
    "white": "#FFFFFF",
}


RISK_COLORS = {
    "Low": "#16A34A",
    "Moderate": "#D4A017",
    "High": "#EA580C",
    "Critical": "#DC2626",
}


RISK_ORDER = [
    "Low",
    "Moderate",
    "High",
    "Critical",
]


PALETTE = [
    "#168B91",
    "#102B40",
    "#2DD4BF",
    "#D4A017",
    "#EA580C",
    "#64748B",
]


# ==========================================================
# 3. CSV DATA ACCESS
# ==========================================================

@st.cache_data(show_spinner=False)
def read_csv(filename):

    path = DATA / filename

    if not path.exists():
        raise FileNotFoundError(path)

    return pd.read_csv(path)


# ==========================================================
# 4. JSON DATA ACCESS
# ==========================================================

@st.cache_data(show_spinner=False)
def read_json(filename):

    path = DATA / filename

    if not path.exists():
        raise FileNotFoundError(path)

    with path.open(encoding="utf-8") as file:

        return json.load(file)


# ==========================================================
# 5. DATABASE ACCESS
# ==========================================================

@st.cache_data(show_spinner=False)
def query(sql):

    if not DB.exists():
        raise FileNotFoundError(DB)

    with duckdb.connect(
        str(DB),
        read_only=True,
    ) as con:

        return con.execute(sql).fetchdf()


# ==========================================================
# 6. FINANCIAL FORMATTING
# ==========================================================

def money(value):

    value = float(value)

    sign = "-" if value < 0 else ""

    value = abs(value)

    if value >= 1e9:
        return f"{sign}${value / 1e9:,.2f}B"

    if value >= 1e6:
        return f"{sign}${value / 1e6:,.2f}M"

    if value >= 1e3:
        return f"{sign}${value / 1e3:,.1f}K"

    return f"{sign}${value:,.2f}"


def number(value):

    return f"{int(value):,}"


def percentage(value, decimals=2):

    return f"{float(value):,.{decimals}f}%"


# ==========================================================
# 7. PAGE HEADERS
# ==========================================================

def header(title, subtitle):

    st.markdown(
        f"""
        <div class="page-header">
            <h1>{escape(title)}</h1>
            <p>{escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# 8. SECTION HEADINGS
# ==========================================================

def section(title):

    st.markdown(
        f"""
        <div class="section-label">
            {escape(title.upper())}
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================================
# 9. PROFESSIONAL CHART STYLING
# ==========================================================

def style_chart(fig, height=350):

    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Arial",
            size=12,
            color=COLORS["navy"],
        ),

        colorway=PALETTE,

        margin=dict(
            l=25,
            r=25,
            t=60,
            b=45,
        ),

        legend=dict(
            orientation="h",
            y=-0.20,
        ),

        title_font_size=16,
    )

    fig.update_xaxes(
        gridcolor="#E2E8F0",
        zeroline=False,
    )

    fig.update_yaxes(
        gridcolor="#E2E8F0",
        zeroline=False,
    )

    return fig


# ==========================================================
# 10. CHART DISPLAY
# ==========================================================

def show_chart(fig, height=350, key=None):

    st.plotly_chart(
        style_chart(fig, height),
        use_container_width=True,

        config={
            "displaylogo": False,
            "responsive": True,
        },

        key=key,
    )


# ==========================================================
# 11. ENTERPRISE RISK GAUGE
# ==========================================================

def risk_gauge(score):

    return go.Figure(
        go.Indicator(

            mode="gauge+number",

            value=float(score),

            number={
                "suffix": " / 100",
                "font": {"size": 34},
            },

            title={
                "text": "Enterprise Vulnerability"
            },

            gauge={

                "axis": {
                    "range": [0, 100]
                },

                "bar": {
                    "color": COLORS["navy"]
                },

                "bgcolor": "#FFFFFF",

                "steps": [

                    {
                        "range": [0, 25],
                        "color": "#DCFCE7",
                    },

                    {
                        "range": [25, 50],
                        "color": "#FEF3C7",
                    },

                    {
                        "range": [50, 75],
                        "color": "#FFEDD5",
                    },

                    {
                        "range": [75, 100],
                        "color": "#FEE2E2",
                    },
                ],
            },
        )
    )


# ==========================================================
# 12. CSV EXPORT
# ==========================================================

def download_table(df, filename, key):

    st.download_button(

        label="Download CSV",

        data=df.to_csv(index=False),

        file_name=filename,

        mime="text/csv",

        key=key,
    )


# ==========================================================
# 13. STANDARD TABLE DISPLAY
# ==========================================================

def display_table(df):

    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True,
    )


# ==========================================================
# END OF MODULE
# ==========================================================
