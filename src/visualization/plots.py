"""
Visualizações de apoio à EDA e à aplicação estratégica (rankings de
municípios em risco, comparações regionais, distribuições).
"""
from __future__ import annotations

import matplotlib.pyplot as plt
import seaborn as sns


def plot_target_distribution(df, target_col: str, ax=None):
    ax = ax or plt.gca()
    sns.countplot(data=df, x=target_col, ax=ax)
    ax.set_title("Distribuição da variável-alvo")
    return ax


def plot_correlation_heatmap(df, numeric_cols, ax=None):
    ax = ax or plt.gca()
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=False, cmap="vlag", center=0, ax=ax)
    ax.set_title("Correlação entre variáveis numéricas")
    return ax


def plot_top_risk_municipalities(df, municipio_col: str, risk_col: str, top_n: int = 20, ax=None):
    """Ranking dos municípios com maior risco educacional (maior probabilidade
    predita de não-alfabetização)."""
    ax = ax or plt.gca()
    top = df.nlargest(top_n, risk_col)
    sns.barplot(data=top, y=municipio_col, x=risk_col, ax=ax)
    ax.set_title(f"Top {top_n} municípios por risco educacional")
    return ax
