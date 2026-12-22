
"""
CHENQO PharmaRisk Intelligence
Stage 06: Machine Learning and Predictive Analytics
"""

from pathlib import Path
import sys
import json
import time

import duckdb
import joblib
import numpy as np
import pandas as pd

from sklearn.inspection import permutation_importance
from sklearn.metrics import (
    roc_curve,
    precision_recall_curve,
    average_precision_score,
)
from sklearn.calibration import calibration_curve


ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT))

from models.predictive_engine import (
    FEATURES,
    TARGET,
    RANDOM_STATE,
    build_models,
    chronological_split,
    select_threshold,
    evaluate_model,
    predict_shipments,
)


START = time.perf_counter()

DB_PATH = ROOT / "database" / "pharmarisk.duckdb"

OUTPUT = ROOT / "data" / "processed"

MODEL_DIR = ROOT / "models" / "trained"

OUTPUT.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================================
# 1. LOAD PREDICTIVE DATASET
# ==========================================================

with duckdb.connect(
    str(DB_PATH),
    read_only=True,
) as con:

    data = con.execute("""
        SELECT
            p.*,
            s.actual_delivery_date
        FROM vw_prediction_dataset p
        JOIN shipments s
            ON p.shipment_id = s.shipment_id
        ORDER BY p.order_date, p.shipment_id
    """).fetchdf()


# ==========================================================
# 2. CHRONOLOGICAL DATA PARTITIONING
# ==========================================================

train, validation, test = chronological_split(data)

X_train = train[FEATURES]
y_train = train[TARGET].astype(int)

X_validation = validation[FEATURES]
y_validation = validation[TARGET].astype(int)

X_test = test[FEATURES]
y_test = test[TARGET].astype(int)


print("=" * 70)
print("CHENQO PHARMARISK INTELLIGENCE")
print("STAGE 06: PREDICTIVE MODEL DEVELOPMENT")
print("=" * 70)

print(f"Total records: {len(data):,}")
print(f"Training records: {len(train):,}")
print(f"Validation records: {len(validation):,}")
print(f"Testing records: {len(test):,}")

print(
    f"Records excluded for outcome availability: "
    f"{len(data) - len(train) - len(validation) - len(test):,}"
)


# ==========================================================
# 3. VALIDATION FRAMEWORK
# ==========================================================

checks = []


def validate(name, condition):

    passed = bool(condition)

    checks.append({
        "control": name,
        "status": "PASS" if passed else "FAIL",
    })

    if not passed:
        raise ValueError(f"Validation failed: {name}")


validate(
    "Source record count",
    len(data) == 15000,
)

validate(
    "Source shipment uniqueness",
    data["shipment_id"].is_unique,
)

validate(
    "Target classes",
    set(data[TARGET].unique()) == {0, 1},
)

validate(
    "Predictor completeness",
    data[FEATURES].notna().all().all(),
)

validate(
    "Training partition nonempty",
    len(train) > 0,
)

validate(
    "Validation partition nonempty",
    len(validation) > 0,
)

validate(
    "Testing partition nonempty",
    len(test) > 0,
)

validate(
    "Chronological training separation",
    train["order_date"].max()
    < validation["order_date"].min(),
)

validate(
    "Chronological testing separation",
    validation["order_date"].max()
    < test["order_date"].min(),
)

validate(
    "Training outcomes available before validation",
    train["actual_delivery_date"].max()
    < validation["order_date"].min(),
)

validate(
    "Validation outcomes available before testing",
    validation["actual_delivery_date"].max()
    < test["order_date"].min(),
)

validate(
    "Training and validation ID separation",
    not set(train["shipment_id"]).intersection(
        validation["shipment_id"]
    ),
)

validate(
    "Training and testing ID separation",
    not set(train["shipment_id"]).intersection(
        test["shipment_id"]
    ),
)

validate(
    "Validation and testing ID separation",
    not set(validation["shipment_id"]).intersection(
        test["shipment_id"]
    ),
)

for name, frame in [
    ("Training", train),
    ("Validation", validation),
    ("Testing", test),
]:

    validate(
        f"{name}: both target classes",
        set(frame[TARGET].unique()) == {0, 1},
    )

forbidden_features = {
    "disruption_flag",
    "disruption_reason",
    "actual_delivery_date",
    "actual_lead_time_days",
    "delay_days",
    "received_units",
}

validate(
    "No post-shipment outcome predictors",
    not forbidden_features.intersection(FEATURES),
)


# ==========================================================
# 4. TRAIN CANDIDATE MODELS
# ==========================================================

models = build_models()

validation_results = []
thresholds = {}

for model_name, model in models.items():

    print(f"\nTraining: {model_name}")

    model.fit(X_train, y_train)

    probabilities = model.predict_proba(
        X_validation
    )[:, 1]

    threshold = select_threshold(
        y_validation,
        probabilities,
    )

    thresholds[model_name] = threshold

    metrics = evaluate_model(
        y_validation,
        probabilities,
        threshold,
    )

    metrics["model"] = model_name
    metrics["partition"] = "Validation"

    validation_results.append(metrics)

    print(
        f"  Validation ROC-AUC: "
        f"{metrics['roc_auc']:.4f}"
    )

    print(
        f"  Validation PR-AUC: "
        f"{metrics['pr_auc']:.4f}"
    )

    print(
        f"  Validation F1: "
        f"{metrics['f1_score']:.4f}"
    )


validation_metrics = pd.DataFrame(
    validation_results
)

# Select the champion using validation data only.

champion_name = validation_metrics.sort_values(
    ["pr_auc", "roc_auc"],
    ascending=False,
).iloc[0]["model"]

champion = models[champion_name]

champion_threshold = thresholds[champion_name]


# ==========================================================
# 5. HELD-OUT TEST EVALUATION
# ==========================================================

test_results = []

roc_records = []
pr_records = []
calibration_records = []

for model_name, model in models.items():

    probabilities = model.predict_proba(
        X_test
    )[:, 1]

    metrics = evaluate_model(
        y_test,
        probabilities,
        thresholds[model_name],
    )

    metrics["model"] = model_name
    metrics["partition"] = "Test"

    test_results.append(metrics)

    validate(
        f"{model_name}: probability bounds",
        np.all(
            (probabilities >= 0)
            & (probabilities <= 1)
        ),
    )

    validate(
        f"{model_name}: confusion reconciliation",
        (
            metrics["true_negatives"]
            + metrics["false_positives"]
            + metrics["false_negatives"]
            + metrics["true_positives"]
        ) == len(test),
    )

    fpr, tpr, _ = roc_curve(
        y_test,
        probabilities,
    )

    for x, y in zip(fpr, tpr):

        roc_records.append({
            "model": model_name,
            "false_positive_rate": float(x),
            "true_positive_rate": float(y),
        })

    precision, recall, _ = precision_recall_curve(
        y_test,
        probabilities,
    )

    for p, r in zip(precision, recall):

        pr_records.append({
            "model": model_name,
            "precision": float(p),
            "recall": float(r),
        })

    observed, predicted = calibration_curve(
        y_test,
        probabilities,
        n_bins=10,
        strategy="quantile",
    )

    for o, p in zip(observed, predicted):

        calibration_records.append({
            "model": model_name,
            "mean_predicted_probability": float(p),
            "observed_disruption_rate": float(o),
        })


test_metrics = pd.DataFrame(test_results)

all_metrics = pd.concat(
    [validation_metrics, test_metrics],
    ignore_index=True,
)

champion_metrics = test_metrics[
    test_metrics["model"] == champion_name
].iloc[0]


# ==========================================================
# 6. FEATURE IMPORTANCE
# ==========================================================

importance = permutation_importance(
    champion,
    X_test,
    y_test,
    scoring="average_precision",
    n_repeats=5,
    random_state=RANDOM_STATE,
    n_jobs=1,
)

feature_importance = pd.DataFrame({

    "feature": FEATURES,

    "importance_mean":
        importance.importances_mean,

    "importance_std":
        importance.importances_std,

}).sort_values(
    "importance_mean",
    ascending=False,
)

feature_importance["rank"] = range(
    1,
    len(feature_importance) + 1,
)

feature_importance["model"] = champion_name


# ==========================================================
# 7. HELD-OUT SHIPMENT RISK PREDICTIONS
# ==========================================================

predictions = predict_shipments(
    champion,
    test,
    champion_threshold,
)

predictions["prediction_partition"] = "Held-out test"

predictions["prediction_correct"] = (
    predictions["predicted_disruption"]
    == predictions[TARGET]
).astype(int)

risk_distribution = (
    predictions
    .groupby(
        "predicted_risk_level",
        as_index=False,
    )
    .agg(
        shipment_count=("shipment_id", "count"),

        actual_disruptions=(
            TARGET, "sum"
        ),

        average_probability=(
            "disruption_probability", "mean"
        ),
    )
)

risk_distribution["observed_disruption_rate_pct"] = (
    100
    * risk_distribution["actual_disruptions"]
    / risk_distribution["shipment_count"]
).round(2)


# ==========================================================
# 8. REVIEW CAPACITY ANALYSIS
# ==========================================================

capacity_records = []

total_disruptions = int(y_test.sum())

for capacity in [0.01, 0.05, 0.10, 0.20, 0.30]:

    review_count = max(
        1,
        int(np.ceil(len(predictions) * capacity)),
    )

    reviewed = predictions.head(review_count)

    captured = int(reviewed[TARGET].sum())

    capacity_records.append({

        "review_capacity_pct": capacity * 100,

        "shipments_reviewed": review_count,

        "disruptions_identified": captured,

        "disruption_capture_rate_pct": round(
            100 * captured
            / max(total_disruptions, 1),
            2,
        ),

        "review_precision_pct": round(
            100 * captured / review_count,
            2,
        ),

        "average_predicted_probability": round(
            float(
                reviewed[
                    "disruption_probability"
                ].mean()
            ), 6
        ),
    })


review_capacity = pd.DataFrame(
    capacity_records
)


# ==========================================================
# 9. DATA PARTITION DOCUMENTATION
# ==========================================================

partition_records = []

for name, frame in [
    ("Training", train),
    ("Validation", validation),
    ("Test", test),
]:

    partition_records.append({

        "partition": name,

        "record_count": len(frame),

        "start_date": str(
            frame["order_date"].min().date()
        ),

        "end_date": str(
            frame["order_date"].max().date()
        ),

        "disrupted_shipments": int(
            frame[TARGET].sum()
        ),

        "disruption_rate_pct": round(
            100 * frame[TARGET].mean(),
            2,
        ),
    })

partitions = pd.DataFrame(partition_records)


# ==========================================================
# 10. FINAL VALIDATION
# ==========================================================

validate(
    "Model comparison coverage",
    len(test_metrics) == 2,
)

validate(
    "Champion model selected",
    champion_name in models,
)

validate(
    "Champion threshold bounds",
    0 <= champion_threshold <= 1,
)

validate(
    "Prediction record reconciliation",
    len(predictions) == len(test),
)

validate(
    "Prediction shipment uniqueness",
    predictions["shipment_id"].is_unique,
)

validate(
    "Feature importance coverage",
    len(feature_importance) == len(FEATURES),
)

validate(
    "Risk distribution reconciliation",
    risk_distribution["shipment_count"].sum()
    == len(test),
)

validate(
    "Review capacity coverage",
    len(review_capacity) == 5,
)

validate(
    "Review capture monotonicity",
    review_capacity[
        "disruptions_identified"
    ].is_monotonic_increasing,
)

validate(
    "Review capture bounds",
    review_capacity[
        "disruption_capture_rate_pct"
    ].between(0, 100).all(),
)


# ==========================================================
# 11. SAVE TRAINED MODEL ARTIFACTS
# ==========================================================

for model_name, model in models.items():

    filename = (
        model_name.lower()
        .replace(" ", "_")
        + ".joblib"
    )

    joblib.dump(
        model,
        MODEL_DIR / filename,
    )


champion_path = MODEL_DIR / "champion_model.joblib"

joblib.dump(
    {
        "model": champion,
        "model_name": champion_name,
        "threshold": champion_threshold,
        "features": FEATURES,
        "data_classification": "Synthetic",
    },
    champion_path,
)

loaded = joblib.load(champion_path)

validate(
    "Saved model prediction reproducibility",
    np.allclose(
        champion.predict_proba(X_test),
        loaded["model"].predict_proba(X_test),
    ),
)


# ==========================================================
# 12. EXPORT ANALYTICAL RESULTS
# ==========================================================

outputs = {

    "ml_model_performance.csv":
        all_metrics,

    "ml_feature_importance.csv":
        feature_importance,

    "ml_roc_curves.csv":
        pd.DataFrame(roc_records),

    "ml_precision_recall_curves.csv":
        pd.DataFrame(pr_records),

    "ml_calibration_curves.csv":
        pd.DataFrame(calibration_records),

    "ml_shipment_predictions.csv":
        predictions,

    "ml_risk_distribution.csv":
        risk_distribution,

    "ml_review_capacity.csv":
        review_capacity,

    "ml_data_partitions.csv":
        partitions,

    "ml_validation_report.csv":
        pd.DataFrame(checks),
}

for filename, frame in outputs.items():

    frame.to_csv(
        OUTPUT / filename,
        index=False,
    )


# ==========================================================
# 13. MODEL SUMMARY
# ==========================================================

summary = {

    "project": "CHENQO PharmaRisk Intelligence",

    "data_classification": "Synthetic",

    "target": TARGET,

    "source_records": len(data),

    "training_records": len(train),

    "validation_records": len(validation),

    "test_records": len(test),

    "excluded_records": (
        len(data)
        - len(train)
        - len(validation)
        - len(test)
    ),

    "predictor_count": len(FEATURES),

    "models_evaluated": len(models),

    "champion_model": champion_name,

    "selection_metric":
        "Validation average precision",

    "classification_threshold": round(
        champion_threshold, 6
    ),

    "test_accuracy": float(
        champion_metrics["accuracy"]
    ),

    "test_precision": float(
        champion_metrics["precision"]
    ),

    "test_recall": float(
        champion_metrics["recall"]
    ),

    "test_f1_score": float(
        champion_metrics["f1_score"]
    ),

    "test_roc_auc": float(
        champion_metrics["roc_auc"]
    ),

    "test_pr_auc": float(
        champion_metrics["pr_auc"]
    ),

    "test_brier_score": float(
        champion_metrics["brier_score"]
    ),

    "test_baseline_pr_auc": round(
        float(y_test.mean()), 6
    ),

    "top_predictive_features": (
        feature_importance.head(5)
        ["feature"].tolist()
    ),

    "validation_controls": len(checks),

    "validation_passed": sum(
        item["status"] == "PASS"
        for item in checks
    ),

    "execution_seconds": round(
        time.perf_counter() - START, 2
    ),

    "final_status": "PASS",
}


with open(
    OUTPUT / "ml_model_summary.json",
    "w",
    encoding="utf-8",
) as file:

    json.dump(summary, file, indent=4)


# ==========================================================
# 14. COMPLETION REPORT
# ==========================================================

print("\n" + "=" * 70)
print("MACHINE LEARNING DEVELOPMENT COMPLETE")
print("=" * 70)

print(
    test_metrics[[
        "model",
        "accuracy",
        "precision",
        "recall",
        "f1_score",
        "roc_auc",
        "pr_auc",
    ]].to_string(index=False)
)

print("-" * 70)

print(
    f"Champion model: "
    f"{summary['champion_model']}"
)

print(
    f"Classification threshold: "
    f"{summary['classification_threshold']}"
)

print(
    f"Test ROC-AUC: "
    f"{summary['test_roc_auc']:.4f}"
)

print(
    f"Test PR-AUC: "
    f"{summary['test_pr_auc']:.4f}"
)

print(
    f"Baseline PR-AUC: "
    f"{summary['test_baseline_pr_auc']:.4f}"
)

print(
    f"Validation controls: "
    f"{summary['validation_controls']}"
)

print(
    f"Validation passed: "
    f"{summary['validation_passed']}"
)

print(
    f"Execution time: "
    f"{summary['execution_seconds']} seconds"
)

print("Data classification: SYNTHETIC")
print("Database access: READ ONLY")
print("Final status: PASS")
print("=" * 70)
