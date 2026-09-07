"""
Pré-processamento: imputação, transformação numérica/categórica e encoding,
encapsulados em um único ColumnTransformer/Pipeline do scikit-learn para
garantir que não haja data leakage entre treino e teste.
"""
from __future__ import annotations

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def build_preprocessor(numeric_features: list[str], categorical_features: list[str]) -> ColumnTransformer:
    """Constrói o ColumnTransformer de pré-processamento.

    Parameters
    ----------
    numeric_features: colunas numéricas (ex.: indicadores socioeconômicos, metas).
    categorical_features: colunas categóricas (ex.: UF, tipo de rede de ensino).
    """
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])

    preprocessor = ColumnTransformer(transformers=[
        ("num", numeric_pipeline, numeric_features),
        ("cat", categorical_pipeline, categorical_features),
    ])

    return preprocessor
