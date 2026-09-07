"""
Avaliação de performance e interpretabilidade do modelo final.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    RocCurveDisplay,
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def evaluate_model(model, X_test, y_test) -> dict:
    """Calcula as métricas principais no conjunto de teste (hold-out)."""
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1] if hasattr(model, "predict_proba") else None

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred),
        "recall": recall_score(y_test, y_pred),
        "f1": f1_score(y_test, y_pred),
    }
    if y_proba is not None:
        metrics["roc_auc"] = roc_auc_score(y_test, y_proba)

    print(classification_report(y_test, y_pred))
    return metrics


def plot_confusion_matrix(model, X_test, y_test, ax=None):
    return ConfusionMatrixDisplay.from_estimator(model, X_test, y_test, ax=ax)


def plot_roc_curve(model, X_test, y_test, ax=None):
    return RocCurveDisplay.from_estimator(model, X_test, y_test, ax=ax)


def get_feature_importance(model, feature_names) -> pd.Series:
    """Extrai a importância das features do classificador final do Pipeline."""
    classifier = model.named_steps["classifier"]
    if hasattr(classifier, "feature_importances_"):
        importances = classifier.feature_importances_
    elif hasattr(classifier, "coef_"):
        importances = np.abs(classifier.coef_[0])
    else:
        raise ValueError("Modelo não expõe feature_importances_ nem coef_.")
    return pd.Series(importances, index=feature_names).sort_values(ascending=False)
