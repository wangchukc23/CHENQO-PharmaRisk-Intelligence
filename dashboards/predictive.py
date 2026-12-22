
"""
============================================================
CHENQO PHARMARISK INTELLIGENCE
Predictive Intelligence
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
    number,
    percentage,
    header,
    section,
    show_chart,
    download_table,
    display_table,
)


# ==========================================================
# 1. MODEL CONFIGURATION
# ==========================================================

MODEL_COLORS = {
    "Logistic Regression": "#168B91",
    "Random Forest": "#102B40",
}


# ==========================================================
# 2. LOAD MACHINE LEARNING OUTPUTS
# ==========================================================

def load_data():

    return {

        "performance": read_csv(
            "ml_model_performance.csv"
        ),

        "importance": read_csv(
            "ml_feature_importance.csv"
        ),

        "predictions": read_csv(
            "ml_shipment_predictions.csv"
        ),

        "roc": read_csv(
            "ml_roc_curves.csv"
        ),

        "precision_recall": read_csv(
            "ml_precision_recall_curves.csv"
        ),

        "calibration": read_csv(
            "ml_calibration_curves.csv"
        ),

        "capacity": read_csv(
            "ml_review_capacity.csv"
        ),

        "distribution": read_csv(
            "ml_risk_distribution.csv"
        ),

        "partitions": read_csv(
            "ml_data_partitions.csv"
        ),

        "validation": read_csv(
            "ml_validation_report.csv"
        ),
    }


# ==========================================================
# 3. IDENTIFY CHAMPION MODEL
# ==========================================================

def get_champion(performance):

    partitions = (
        performance["partition"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    validation = performance[
        partitions.isin(["validation", "val"])
    ]

    if validation.empty:

        raise ValueError(
            "Validation model results are missing."
        )

    champion = validation.sort_values(
        ["pr_auc", "roc_auc"],
        ascending=False,
    ).iloc[0]["model"]

    test = performance[
        (partitions == "test")
        & (performance["model"] == champion)
    ]

    if len(test) != 1:

        raise ValueError(
            "Champion test results could not "
            "be uniquely identified."
        )

    return champion, test.iloc[0]


# ==========================================================
# 4. PREDICTIVE PERFORMANCE OVERVIEW
# ==========================================================

def render_overview(data):

    section("Predictive Intelligence Overview")

    champion, result = get_champion(
        data["performance"]
    )

    predictions = data["predictions"]

    baseline = predictions[
        "disruption_flag"
    ].mean()

    a, b, c, d = st.columns(4)

    a.metric(
        "Champion Model",
        str(champion),
    )

    b.metric(
        "Test Shipments",
        number(len(predictions)),
    )

    c.metric(
        "ROC-AUC",
        f"{result['roc_auc']:.4f}",
    )

    d.metric(
        "Average Precision",
        f"{result['pr_auc']:.4f}",
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Precision",
        percentage(
            result["precision"] * 100
        ),
    )

    b.metric(
        "Recall",
        percentage(
            result["recall"] * 100
        ),
    )

    c.metric(
        "F1-Score",
        f"{result['f1_score']:.4f}",
    )

    d.metric(
        "Decision Threshold",
        f"{result['threshold']:.4f}",
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Accuracy",
        percentage(
            result["accuracy"] * 100
        ),
    )

    b.metric(
        "Balanced Accuracy",
        percentage(
            result["balanced_accuracy"] * 100
        ),
    )

    c.metric(
        "Brier Score",
        f"{result['brier_score']:.4f}",
    )

    d.metric(
        "Baseline Average Precision",
        f"{baseline:.4f}",
    )

    if result["roc_auc"] < 0.65:

        st.warning(
            "The champion model demonstrates "
            "modest predictive discrimination. "
            "Its predictions should support "
            "human review rather than automated "
            "procurement decisions."
        )

    st.caption(
        "Champion selection uses validation "
        "average precision, followed by ROC-AUC. "
        "The reported performance metrics are "
        "from the held-out test partition."
    )

    return champion, result


# ==========================================================
# 5. MODEL PERFORMANCE COMPARISON
# ==========================================================

def render_model_comparison(performance):

    section("Machine Learning Model Comparison")

    test = performance[
        performance["partition"]
        .astype(str)
        .str.lower()
        .str.strip()
        .eq("test")
    ].copy()

    metrics = [
        "accuracy",
        "balanced_accuracy",
        "precision",
        "recall",
        "f1_score",
        "roc_auc",
        "pr_auc",
    ]

    metric_names = {
        "accuracy": "Accuracy",
        "balanced_accuracy": "Balanced Accuracy",
        "precision": "Precision",
        "recall": "Recall",
        "f1_score": "F1-Score",
        "roc_auc": "ROC-AUC",
        "pr_auc": "Average Precision",
    }

    comparison = test.melt(
        id_vars="model",
        value_vars=metrics,
        var_name="metric",
        value_name="score",
    )

    comparison["metric"] = (
        comparison["metric"]
        .map(metric_names)
    )

    fig = px.bar(
        comparison,
        x="metric",
        y="score",
        color="model",
        barmode="group",
        color_discrete_map=MODEL_COLORS,
        title="Held-Out Model Performance",
        labels={
            "metric": "Evaluation Metric",
            "score": "Performance Score",
            "model": "Machine Learning Model",
        },
    )

    fig.update_yaxes(
        range=[0, 1]
    )

    show_chart(
        fig,
        height=450,
        key="ml_model_comparison",
    )

    columns = [
        "model",
        "threshold",
        "accuracy",
        "balanced_accuracy",
        "precision",
        "recall",
        "f1_score",
        "roc_auc",
        "pr_auc",
        "brier_score",
    ]

    register = test[columns].copy()

    register = register.rename(columns={
        "model": "Model",
        "threshold": "Threshold",
        "accuracy": "Accuracy",
        "balanced_accuracy": "Balanced Accuracy",
        "precision": "Precision",
        "recall": "Recall",
        "f1_score": "F1-Score",
        "roc_auc": "ROC-AUC",
        "pr_auc": "Average Precision",
        "brier_score": "Brier Score",
    })

    display_table(
        register.round(4)
    )

    download_table(
        register,
        "predictive_model_comparison.csv",
        "download_ml_model_comparison",
    )


# ==========================================================
# 6. ROC CURVE ANALYSIS
# ==========================================================

def render_roc(data):

    fig = px.line(
        data,
        x="false_positive_rate",
        y="true_positive_rate",
        color="model",
        color_discrete_map=MODEL_COLORS,
        title="Receiver Operating Characteristic",
        labels={
            "false_positive_rate":
                "False Positive Rate",
            "true_positive_rate":
                "True Positive Rate",
            "model": "Model",
        },
    )

    fig.add_trace(
        go.Scatter(
            x=[0, 1],
            y=[0, 1],
            mode="lines",
            name="Random Classifier",
            line={
                "color": "#94A3B8",
                "dash": "dash",
            },
        )
    )

    fig.update_xaxes(
        range=[0, 1]
    )

    fig.update_yaxes(
        range=[0, 1]
    )

    show_chart(
        fig,
        height=430,
        key="ml_roc_curve",
    )


# ==========================================================
# 7. PRECISION-RECALL ANALYSIS
# ==========================================================

def render_precision_recall(
    data,
    predictions,
):

    baseline = float(
        predictions["disruption_flag"].mean()
    )

    fig = px.line(
        data,
        x="recall",
        y="precision",
        color="model",
        color_discrete_map=MODEL_COLORS,
        title="Precision-Recall Curve",
        labels={
            "recall": "Recall",
            "precision": "Precision",
            "model": "Model",
        },
    )

    fig.add_hline(
        y=baseline,
        line_dash="dash",
        line_color="#94A3B8",
        annotation_text=(
            f"Baseline: {baseline:.3f}"
        ),
    )

    fig.update_xaxes(
        range=[0, 1]
    )

    fig.update_yaxes(
        range=[0, 1]
    )

    show_chart(
        fig,
        height=430,
        key="ml_precision_recall_curve",
    )


# ==========================================================
# 8. MODEL CALIBRATION
# ==========================================================

def render_calibration(data):

    section("Probability Calibration Intelligence")

    fig = px.line(
        data,
        x="mean_predicted_probability",
        y="observed_disruption_rate",
        color="model",
        markers=True,
        color_discrete_map=MODEL_COLORS,
        title="Predicted vs. Observed Disruption Rates",
        labels={
            "mean_predicted_probability":
                "Mean Predicted Probability",
            "observed_disruption_rate":
                "Observed Disruption Rate",
            "model": "Model",
        },
    )

    fig.add_trace(
        go.Scatter(
            x=[0, 1],
            y=[0, 1],
            mode="lines",
            name="Perfect Calibration",
            line={
                "color": "#94A3B8",
                "dash": "dash",
            },
        )
    )

    fig.update_xaxes(
        range=[0, 1],
        tickformat=".0%",
    )

    fig.update_yaxes(
        range=[0, 1],
        tickformat=".0%",
    )

    show_chart(
        fig,
        height=440,
        key="ml_calibration_curve",
    )

    st.caption(
        "Calibration compares predicted "
        "probabilities with observed event "
        "frequencies. The diagonal represents "
        "perfect calibration."
    )


# ==========================================================
# 9. CONFUSION MATRIX
# ==========================================================

def render_confusion_matrix(performance):

    section("Classification Performance Intelligence")

    test = performance[
        performance["partition"]
        .astype(str)
        .str.lower()
        .str.strip()
        .eq("test")
    ]

    selected_model = st.selectbox(
        "Select model for classification analysis",
        options=test["model"].tolist(),
        key="ml_confusion_model",
    )

    result = test[
        test["model"] == selected_model
    ].iloc[0]

    tn = int(result["true_negatives"])
    fp = int(result["false_positives"])
    fn = int(result["false_negatives"])
    tp = int(result["true_positives"])

    left, right = st.columns([3, 2])

    with left:

        fig = px.imshow(
            [
                [tn, fp],
                [fn, tp],
            ],
            x=[
                "Predicted Normal",
                "Predicted Disruption",
            ],
            y=[
                "Actual Normal",
                "Actual Disruption",
            ],
            text_auto=True,
            aspect="auto",
            color_continuous_scale=[
                "#F1F5F9",
                "#168B91",
                "#102B40",
            ],
            title=f"{selected_model} Confusion Matrix",
            labels={
                "x": "Predicted Class",
                "y": "Actual Class",
                "color": "Shipments",
            },
        )

        show_chart(
            fig,
            height=390,
            key="ml_confusion_matrix",
        )

    with right:

        st.metric(
            "True Positives",
            number(tp),
        )

        st.metric(
            "False Positives",
            number(fp),
        )

        st.metric(
            "False Negatives",
            number(fn),
        )

        st.metric(
            "True Negatives",
            number(tn),
        )

    st.caption(
        "False negatives represent disrupted "
        "shipments that the model did not flag. "
        "False positives represent normal "
        "shipments flagged for potential review."
    )


# ==========================================================
# 10. DATA PARTITION INTELLIGENCE
# ==========================================================

def render_partitions(data):

    section("Training and Evaluation Data Integrity")

    fig = px.bar(
        data,
        x="partition",
        y="record_count",
        color="partition",
        title="Chronological Data Partitions",
        labels={
            "partition": "Data Partition",
            "record_count": "Shipment Records",
        },
    )

    fig.update_layout(
        showlegend=False
    )

    show_chart(
        fig,
        height=350,
        key="ml_data_partitions",
    )

    display_table(data)

    st.caption(
        "Chronological partitioning and "
        "outcome-availability exclusions were "
        "used during Stage 06 to reduce "
        "temporal information leakage."
    )


# ==========================================================
# 11. EXPLAINABLE AI
# ==========================================================

def render_feature_importance(data):

    section("Explainable Machine Learning")

    models = sorted(
        data["model"].dropna().unique()
    )

    selected_model = st.selectbox(
        "Select model for feature importance",
        options=models,
        key="ml_importance_model",
    )

    filtered = data[
        data["model"] == selected_model
    ].copy()

    top_n = st.select_slider(
        "Number of features to display",
        options=[5, 10, 15, 20],
        value=10,
        key="ml_importance_top_n",
    )

    ranked = filtered.nlargest(
        top_n,
        "importance_mean",
    ).sort_values(
        "importance_mean"
    )

    ranked["feature_label"] = (
        ranked["feature"]
        .str.replace("_", " ", regex=False)
        .str.title()
    )

    fig = px.bar(
        ranked,
        x="importance_mean",
        y="feature_label",
        error_x="importance_std",
        orientation="h",
        title="Permutation Feature Importance",
        color_discrete_sequence=[
            COLORS["teal"]
        ],
        labels={
            "importance_mean":
                "Mean Importance",
            "feature_label":
                "Predictive Feature",
        },
    )

    fig.add_vline(
        x=0,
        line_color="#94A3B8",
        line_dash="dash",
    )

    show_chart(
        fig,
        height=max(420, len(ranked) * 35 + 120),
        key="ml_feature_importance",
    )

    display_table(
        filtered.sort_values("rank")
    )

    download_table(
        filtered,
        "predictive_feature_importance.csv",
        "download_ml_feature_importance",
    )

    st.info(
        "Permutation importance measures how "
        "model performance changes when a "
        "feature is randomly shuffled. It "
        "does not establish causality or "
        "explain the direction of an individual "
        "shipment prediction."
    )

    with st.expander(
        "Interpretation and limitations"
    ):

        st.markdown(
            """
- Positive importance indicates that
  shuffling the feature reduced model
  performance on average.

- Negative importance can occur because
  of sampling variation, noise or model
  instability.

- Error bars represent the recorded
  variability across permutation repeats.

- Correlated features may share or
  obscure predictive importance.

- Feature importance is not a causal
  measure of disruption risk.

- This module presents global model
  explainability rather than individual
  SHAP explanations.
            """
        )


# ==========================================================
# 12. PREDICTED RISK DISTRIBUTION
# ==========================================================

def render_risk_distribution(data):

    section("Predicted Shipment Risk Intelligence")

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            data,
            names="predicted_risk_level",
            values="shipment_count",
            color="predicted_risk_level",
            color_discrete_map=RISK_COLORS,
            hole=0.60,
            title="Predicted Shipment Risk Distribution",
        )

        fig.update_traces(
            textinfo="label+value"
        )

        show_chart(
            fig,
            height=410,
            key="ml_risk_distribution",
        )

    with right:

        fig = px.bar(
            data,
            x="predicted_risk_level",
            y="observed_disruption_rate_pct",
            color="predicted_risk_level",
            color_discrete_map=RISK_COLORS,
            category_orders={
                "predicted_risk_level":
                    RISK_ORDER
            },
            title="Observed Disruptions by Risk Level",
            labels={
                "predicted_risk_level":
                    "Predicted Risk Level",
                "observed_disruption_rate_pct":
                    "Observed Disruption Rate (%)",
            },
        )

        fig.update_yaxes(
            ticksuffix="%"
        )

        fig.update_layout(
            showlegend=False
        )

        show_chart(
            fig,
            height=410,
            key="ml_observed_risk_distribution",
        )

    display_table(data)

    st.caption(
        "Risk classifications are illustrative "
        "probability bands, not validated "
        "clinical or operational risk thresholds."
    )


# ==========================================================
# 13. REVIEW CAPACITY INTELLIGENCE
# ==========================================================

def render_review_capacity(data):

    section("Risk-Based Shipment Review Capacity")

    data = data.sort_values(
        "review_capacity_pct"
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data["review_capacity_pct"],
            y=data["disruption_capture_rate_pct"],
            mode="lines+markers",
            name="Disruption Capture Rate",
            line={
                "color": COLORS["teal"],
                "width": 3,
            },
        )
    )

    fig.add_trace(
        go.Scatter(
            x=data["review_capacity_pct"],
            y=data["review_precision_pct"],
            mode="lines+markers",
            name="Review Precision",
            line={
                "color": COLORS["navy"],
                "width": 3,
            },
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[0, 100],
            y=[0, 100],
            mode="lines",
            name="Random Review Reference",
            line={
                "color": "#94A3B8",
                "dash": "dash",
            },
        )
    )

    fig.update_layout(
        title="Review Capacity and Detection Trade-Off",
        xaxis_title="Shipments Reviewed (%)",
        yaxis_title="Performance (%)",
    )

    fig.update_xaxes(
        ticksuffix="%",
        range=[
            0,
            float(data["review_capacity_pct"].max())
            + 2,
        ],
    )

    fig.update_yaxes(
        ticksuffix="%",
        range=[0, 100],
    )

    show_chart(
        fig,
        height=430,
        key="ml_review_capacity",
    )

    selected_capacity = st.select_slider(
        "Select available shipment review capacity",
        options=data[
            "review_capacity_pct"
        ].tolist(),
        value=data[
            "review_capacity_pct"
        ].tolist()[0],
        key="ml_capacity_selector",
    )

    selected = data[
        data["review_capacity_pct"]
        == selected_capacity
    ].iloc[0]

    a, b, c, d = st.columns(4)

    a.metric(
        "Shipments Reviewed",
        number(
            selected["shipments_reviewed"]
        ),
    )

    b.metric(
        "Disruptions Identified",
        number(
            selected["disruptions_identified"]
        ),
    )

    c.metric(
        "Disruption Capture",
        percentage(
            selected["disruption_capture_rate_pct"]
        ),
    )

    d.metric(
        "Review Precision",
        percentage(
            selected["review_precision_pct"]
        ),
    )

    display_table(data)

    download_table(
        data,
        "predictive_review_capacity.csv",
        "download_ml_review_capacity",
    )

    st.caption(
        "Capacity analysis ranks historical "
        "held-out shipments by predicted "
        "disruption probability. Observed "
        "outcomes are used retrospectively "
        "to evaluate review effectiveness."
    )


# ==========================================================
# 14. SHIPMENT PREDICTION REGISTER
# ==========================================================

def render_prediction_register(data):

    section("Shipment-Level Prediction Register")

    a, b, c = st.columns(3)

    risks = a.multiselect(
        "Predicted risk level",
        options=RISK_ORDER,
        key="ml_register_risk_filter",
    )

    modes = b.multiselect(
        "Transport mode",
        options=sorted(
            data["transport_mode"].unique()
        ),
        key="ml_register_mode_filter",
    )

    criticalities = c.multiselect(
        "Product criticality",
        options=sorted(
            data["criticality"].unique()
        ),
        key="ml_register_criticality_filter",
    )

    filtered = data.copy()

    if risks:

        filtered = filtered[
            filtered["predicted_risk_level"]
            .isin(risks)
        ]

    if modes:

        filtered = filtered[
            filtered["transport_mode"]
            .isin(modes)
        ]

    if criticalities:

        filtered = filtered[
            filtered["criticality"]
            .isin(criticalities)
        ]

    flagged_only = st.checkbox(
        "Show only model-flagged shipments",
        value=False,
        key="ml_flagged_only",
    )

    if flagged_only:

        filtered = filtered[
            filtered["predicted_disruption"] == 1
        ]

    if filtered.empty:

        st.warning(
            "No shipments match the selected filters."
        )

        return

    filtered = filtered.sort_values(
        "disruption_probability",
        ascending=False,
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Selected Shipments",
        number(len(filtered)),
    )

    b.metric(
        "Average Predicted Probability",
        percentage(
            filtered[
                "disruption_probability"
            ].mean() * 100
        ),
    )

    c.metric(
        "Model-Flagged Shipments",
        number(
            filtered["predicted_disruption"].sum()
        ),
    )

    d.metric(
        "Observed Disruptions",
        number(
            filtered["disruption_flag"].sum()
        ),
    )

    columns = {
        "shipment_id": "Shipment ID",
        "order_date": "Order Date",
        "supplier_id": "Supplier ID",
        "product_id": "Product ID",
        "transport_mode": "Transport Mode",
        "criticality": "Criticality",
        "disruption_probability":
            "Disruption Probability",
        "predicted_risk_level":
            "Predicted Risk",
        "predicted_disruption":
            "Model Flag",
        "disruption_flag":
            "Observed Outcome",
        "recommended_action":
            "Recommended Action",
    }

    register = filtered[
        list(columns.keys())
    ].rename(
        columns=columns
    )

    st.dataframe(
        register,
        hide_index=True,
        use_container_width=True,
        column_config={

            "Disruption Probability":
                st.column_config.ProgressColumn(
                    min_value=0,
                    max_value=1,
                    format="%.4f",
                ),
        },
    )

    download_table(
        filtered,
        "predictive_shipment_register.csv",
        "download_ml_shipment_register",
    )

    st.caption(
        "The register contains historical "
        "held-out predictions. Observed outcomes "
        "are shown for retrospective evaluation "
        "and are not prospective model inputs."
    )


# ==========================================================
# 15. MACHINE LEARNING VALIDATION
# ==========================================================

def render_validation(data):

    section("Machine Learning Validation Controls")

    status = (
        data["status"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    passed = int(
        status.eq("PASS").sum()
    )

    failed = int(
        status.eq("FAIL").sum()
    )

    other = len(data) - passed - failed

    a, b, c, d = st.columns(4)

    a.metric(
        "Controls Assessed",
        number(len(data)),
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
        "Other Statuses",
        number(other),
    )

    if len(data) > 0 and passed == len(data):

        st.success(
            "All recorded Stage 06 technical "
            "validation controls passed."
        )

    else:

        st.warning(
            "One or more validation controls "
            "require investigation."
        )

    display_table(data)

    download_table(
        data,
        "predictive_validation_controls.csv",
        "download_ml_validation_controls",
    )

    st.caption(
        "Technical validation confirms the "
        "recorded pipeline checks. It does "
        "not establish real-world predictive "
        "validity or operational readiness."
    )


# ==========================================================
# 16. MODEL EVALUATION TAB
# ==========================================================

def render_evaluation_tab(data):

    render_model_comparison(
        data["performance"]
    )

    section("Model Discrimination Analysis")

    left, right = st.columns(2)

    with left:

        render_roc(
            data["roc"]
        )

    with right:

        render_precision_recall(
            data["precision_recall"],
            data["predictions"],
        )

    render_calibration(
        data["calibration"]
    )

    render_confusion_matrix(
        data["performance"]
    )

    render_partitions(
        data["partitions"]
    )

    render_validation(
        data["validation"]
    )


# ==========================================================
# 17. EXPLAINABILITY TAB
# ==========================================================

def render_explainability_tab(data):

    render_feature_importance(
        data["importance"]
    )


# ==========================================================
# 18. RISK PRIORITIZATION TAB
# ==========================================================

def render_prioritization_tab(data):

    render_risk_distribution(
        data["distribution"]
    )

    render_review_capacity(
        data["capacity"]
    )

    render_prediction_register(
        data["predictions"]
    )


# ==========================================================
# 19. MAIN PREDICTIVE INTELLIGENCE DASHBOARD
# ==========================================================

def render():

    header(
        "Predictive Intelligence",
        "Machine learning evaluation, explainable "
        "risk assessment and risk-based shipment "
        "review prioritization.",
    )

    data = load_data()

    render_overview(data)

    evaluation, explainability, prioritization = (
        st.tabs([
            "Model Evaluation",
            "Explainable AI",
            "Risk Prioritization",
        ])
    )

    with evaluation:

        render_evaluation_tab(data)

    with explainability:

        render_explainability_tab(data)

    with prioritization:

        render_prioritization_tab(data)

    st.info(
        "Predictive Intelligence is based on "
        "synthetic historical shipment data. "
        "The displayed results are retrospective "
        "held-out evaluations, not live shipment "
        "forecasts. Human review and external "
        "validation are required before any "
        "operational application."
    )


# ==========================================================
# END OF MODULE
# ==========================================================
