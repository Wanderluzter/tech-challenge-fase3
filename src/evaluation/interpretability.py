"""
Interpretabilidade do modelo com SHAP Values.
"""
from __future__ import annotations

import shap


def compute_shap_values(model, X_sample):
    """Calcula SHAP values para o classificador final do Pipeline.

    `model` é o Pipeline completo (preprocessor + classifier); usar o
    TreeExplainer para modelos baseados em árvore ou o Explainer genérico
    caso contrário. `X_sample` deve ser uma amostra de X já no formato de
    entrada do Pipeline (dados brutos, antes do preprocessor).
    """
    preprocessor = model.named_steps["preprocessor"]
    classifier = model.named_steps["classifier"]

    X_transformed = preprocessor.transform(X_sample)
    explainer = shap.Explainer(classifier, X_transformed)
    shap_values = explainer(X_transformed)
    return shap_values


def plot_shap_summary(shap_values, feature_names=None):
    shap.summary_plot(shap_values, feature_names=feature_names)
