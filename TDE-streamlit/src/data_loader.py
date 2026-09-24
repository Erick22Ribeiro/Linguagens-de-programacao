"""Carregamento e preparação da base de dados de vendas."""

from pathlib import Path

import pandas as pd
import streamlit as st

CAMINHO_CSV = Path(__file__).resolve().parent.parent / "data" / "vendas.csv"


@st.cache_data
def carregar_dados(caminho: Path = CAMINHO_CSV) -> pd.DataFrame:
    """Lê o CSV de vendas e prepara colunas derivadas usadas no dashboard."""
    df = pd.read_csv(caminho, parse_dates=["data"])
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    df["mes"] = df["data"].dt.to_period("M").dt.to_timestamp()
    return df


def filtrar_por_categoria(df: pd.DataFrame, categorias_selecionadas: list[str]) -> pd.DataFrame:
    """Retorna apenas as linhas cujas categorias estão na seleção do usuário."""
    if not categorias_selecionadas:
        return df
    return df[df["categoria"].isin(categorias_selecionadas)]
