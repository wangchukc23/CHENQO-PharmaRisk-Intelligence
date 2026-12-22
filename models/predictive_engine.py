
"""
CHENQO PharmaRisk Intelligence
Predictive Shipment Disruption Engine
"""

import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler,
)
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    precision_recall_curve,
)


RANDOM_STATE = 42

TARGET = "disruption_flag"

NUMERIC_FEATURES = [
    "planned_lead_time_days",
    "ordered_units",
    "years_in_operation",
    "annual_capacity_units",
    "on_time_delivery_rate",
    "quality_acceptance_rate",
    "financial_stability_score",
    "compliance_score",
    "geopolitical_risk",
    "logistics_risk",
    "regulatory_risk",
    "country_risk_score",
    "cold_chain_required",
]

CATEGORICAL_FEATURES = [
    "transport_mode",
    "criticality",
    "therapeutic_category",
]

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES


def build_preprocessor():

    numeric_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="median"),
        ),
        (
            "scaler",
            StandardScaler(),
        ),
    ])

    categorical_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="most_frequent"),
        ),
        (
            "encoder",
            OneHotEncoder(
                handle_unknown="ignore",
                sparse_output=False,
            ),
        ),
    ])

    return ColumnTransformer([
        (
            "numeric",
            numeric_pipeline,
            NUMERIC_FEATURES,
        ),
        (
            "categorical",
            categorical_pipeline,
            CATEGORICAL_FEATURES,
        ),
    ])


def build_models():

    return {

        "Logistic Regression": Pipeline([
            ("preprocessor", build_preprocessor()),

            ("classifier", LogisticRegression(
                max_iter=2000,
                random_state=RANDOM_STATE,
            )),
        ]),

        "Random Forest": Pipeline([
            ("preprocessor", build_preprocessor()),

            ("classifier", RandomForestClassifier(
                n_estimators=250,
                max_depth=10,
                min_samples_leaf=15,
                random_state=RANDOM_STATE,
                n_jobs=-1,
            )),
        ]),
    }


def chronological_split(df):

    data = df.copy()

    data["order_date"] = pd.to_datetime(
        data["order_date"]
    )

    data["actual_delivery_date"] = pd.to_datetime(
        data["actual_delivery_date"]
    )

    data = data.sort_values(
        ["order_date", "shipment_id"]
    ).reset_index(drop=True)

    dates = sorted(data["order_date"].unique())

    validation_start = pd.Timestamp(
        dates[int(len(dates) * 0.70)]
    )

    test_start = pd.Timestamp(
        dates[int(len(dates) * 0.85)]
    )

    train = data[
        (data["order_date"] < validation_start)
        & (
            data["actual_delivery_date"]
            < validation_start
        )
    ].copy()

    validation = data[
        (data["order_date"] >= validation_start)
        & (data["order_date"] < test_start)
        & (
            data["actual_delivery_date"]
            < test_start
        )
    ].copy()

    test = data[
        data["order_date"] >= test_start
    ].copy()

    return train, validation, test


def select_threshold(y_true, probabilities):

    precision, recall, thresholds = (
        precision_recall_curve(
            y_true,
            probabilities,
        )
    )

    if len(thresholds) == 0:
        return 0.50

    f1 = (
        2 * precision[:-1] * recall[:-1]
        / np.maximum(
            precision[:-1] + recall[:-1],
            1e-12,
        )
    )

    best = int(np.argmax(f1))

    return float(thresholds[best])


def evaluate_model(
    y_true,
    probabilities,
    threshold=0.50,
):

    predictions = (
        probabilities >= threshold
    ).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_true,
        predictions,
        labels=[0, 1],
    ).ravel()

    return {

        "threshold": round(float(threshold), 6),

        "accuracy": round(
            accuracy_score(y_true, predictions), 6
        ),

        "balanced_accuracy": round(
            balanced_accuracy_score(
                y_true, predictions
            ), 6
        ),

        "precision": round(
            precision_score(
                y_true,
                predictions,
                zero_division=0,
            ), 6
        ),

        "recall": round(
            recall_score(
                y_true,
                predictions,
                zero_division=0,
            ), 6
        ),

        "f1_score": round(
            f1_score(
                y_true,
                predictions,
                zero_division=0,
            ), 6
        ),

        "roc_auc": round(
            roc_auc_score(
                y_true, probabilities
            ), 6
        ),

        "pr_auc": round(
            average_precision_score(
                y_true, probabilities
            ), 6
        ),

        "brier_score": round(
            brier_score_loss(
                y_true, probabilities
            ), 6
        ),

        "true_negatives": int(tn),
        "false_positives": int(fp),
        "false_negatives": int(fn),
        "true_positives": int(tp),
    }


def classify_probability(probability):

    if probability < 0.10:
        return "Low"

    if probability < 0.20:
        return "Moderate"

    if probability < 0.35:
        return "High"

    return "Critical"


def predict_shipments(model, data, threshold):

    result = data.copy()

    result["disruption_probability"] = (
        model.predict_proba(
            result[FEATURES]
        )[:, 1]
    )

    result["predicted_disruption"] = (
        result["disruption_probability"]
        >= threshold
    ).astype(int)

    result["predicted_risk_level"] = (
        result["disruption_probability"]
        .apply(classify_probability)
    )

    result["recommended_action"] = np.select(
        [
            result["predicted_risk_level"]
            == "Critical",

            result["predicted_risk_level"]
            == "High",

            result["predicted_risk_level"]
            == "Moderate",
        ],

        [
            "Immediate shipment review",
            "Prioritize monitoring",
            "Apply routine risk controls",
        ],

        default="Standard monitoring",
    )

    return result.sort_values(
        "disruption_probability",
        ascending=False,
    ).reset_index(drop=True)
