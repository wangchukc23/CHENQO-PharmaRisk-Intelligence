
"""
Independent Machine Learning Evaluation Tests
"""

import numpy as np
import pytest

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
)


pytestmark = pytest.mark.predictive


@pytest.fixture
def champion_result(model_performance):

    validation = model_performance[
        model_performance["partition"]
        .astype(str)
        .str.lower()
        .isin(["validation", "val"])
    ]

    champion = validation.sort_values(
        ["pr_auc", "roc_auc"],
        ascending=False,
    ).iloc[0]["model"]

    result = model_performance[
        (
            model_performance["partition"]
            .astype(str)
            .str.lower()
            .eq("test")
        )
        & (
            model_performance["model"]
            == champion
        )
    ]

    assert len(result) == 1

    return result.iloc[0]


def test_champion_model(champion_result):

    assert champion_result["model"] == (
        "Logistic Regression"
    )


def test_prediction_count(predictions):

    assert len(predictions) == 2347


def test_prediction_identifiers(predictions):

    assert predictions[
        "shipment_id"
    ].is_unique


def test_probability_bounds(predictions):

    assert predictions[
        "disruption_probability"
    ].between(0, 1).all()


def test_binary_outcomes(predictions):

    assert predictions[
        "disruption_flag"
    ].isin([0, 1]).all()

    assert predictions[
        "predicted_disruption"
    ].isin([0, 1]).all()


@pytest.mark.parametrize(
    "metric,function",
    [
        ("accuracy", accuracy_score),
        ("balanced_accuracy", balanced_accuracy_score),
        ("precision", precision_score),
        ("recall", recall_score),
        ("f1_score", f1_score),
    ],
)
def test_classification_metrics(
    predictions,
    champion_result,
    metric,
    function,
):

    actual = function(
        predictions["disruption_flag"],
        predictions["predicted_disruption"],
    )

    assert actual == pytest.approx(
        champion_result[metric],
        abs=1e-6,
        rel=0,
    )


@pytest.mark.parametrize(
    "metric,function",
    [
        ("roc_auc", roc_auc_score),
        ("pr_auc", average_precision_score),
        ("brier_score", brier_score_loss),
    ],
)
def test_probability_metrics(
    predictions,
    champion_result,
    metric,
    function,
):

    actual = function(
        predictions["disruption_flag"],
        predictions["disruption_probability"],
    )

    assert actual == pytest.approx(
        champion_result[metric],
        abs=1e-5,
        rel=0,
    )


def test_confusion_matrix(
    predictions,
    champion_result,
):

    actual = confusion_matrix(
        predictions["disruption_flag"],
        predictions["predicted_disruption"],
        labels=[0, 1],
    )

    expected = np.array([
        [
            champion_result["true_negatives"],
            champion_result["false_positives"],
        ],
        [
            champion_result["false_negatives"],
            champion_result["true_positives"],
        ],
    ])

    np.testing.assert_array_equal(
        actual,
        expected,
    )


def test_average_precision_baseline(
    predictions,
    champion_result,
):

    baseline = predictions[
        "disruption_flag"
    ].mean()

    assert champion_result[
        "pr_auc"
    ] > baseline


def test_threshold_consistency(
    predictions,
    champion_result,
):

    threshold = float(
        champion_result["threshold"]
    )

    probabilities = predictions[
        "disruption_probability"
    ].to_numpy()

    expected = (
        probabilities >= threshold
    ).astype(int)

    actual = predictions[
        "predicted_disruption"
    ].to_numpy()

    mismatches = expected != actual

    # Allow differences only immediately
    # around the rounded exported threshold.

    assert np.all(
        np.abs(
            probabilities[mismatches]
            - threshold
        ) <= 1e-6
    )


def test_prediction_correctness(
    predictions,
):

    expected = (
        predictions["disruption_flag"]
        == predictions["predicted_disruption"]
    ).astype(int)

    actual = predictions[
        "prediction_correct"
    ].astype(int)

    assert expected.eq(actual).all()


def test_champion_roc_auc(champion_result):

    assert champion_result[
        "roc_auc"
    ] == pytest.approx(
        0.589133,
        abs=1e-6,
        rel=0,
    )
