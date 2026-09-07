"""
Treinamento do modelo supervisionado (alfabetizado / não alfabetizado).

O pré-processamento (src/preprocessing/pipeline.py) é integrado diretamente
ao modelo via Pipeline do sklearn, e o split treino/validação/teste deve
ocorrer ANTES de qualquer ajuste (fit) de transformadores, para evitar
data leakage.
"""
from __future__ import annotations

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline

from src.preprocessing.pipeline import build_preprocessor

RANDOM_STATE = 42


def split_data(df, target_col: str, test_size: float = 0.2):
    X = df.drop(columns=[target_col])
    y = df[target_col]
    return train_test_split(
        X, y, test_size=test_size, stratify=y, random_state=RANDOM_STATE
    )


def build_baseline_pipeline(numeric_features, categorical_features) -> Pipeline:
    """Baseline simples de referência (Regressão Logística)."""
    preprocessor = build_preprocessor(numeric_features, categorical_features)
    return Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
    ])


def build_candidate_pipeline(numeric_features, categorical_features) -> Pipeline:
    """Modelo candidato principal (Random Forest); trocar/ajustar após comparação."""
    preprocessor = build_preprocessor(numeric_features, categorical_features)
    return Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(random_state=RANDOM_STATE)),
    ])


def cross_validate_model(pipeline: Pipeline, X, y, cv_splits: int = 5, scoring=None):
    """Validação cruzada estratificada para checar generalização/overfitting."""
    if scoring is None:
        scoring = ["accuracy", "precision", "recall", "f1", "roc_auc"]
    cv = StratifiedKFold(n_splits=cv_splits, shuffle=True, random_state=RANDOM_STATE)
    return cross_validate(pipeline, X, y, cv=cv, scoring=scoring, return_train_score=True)
