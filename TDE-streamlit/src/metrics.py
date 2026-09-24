"""Cálculo de métricas e agregações a partir do DataFrame de vendas filtrado."""

import pandas as pd


def calcular_receita_total(df: pd.DataFrame) -> float:
    return float(df["receita"].sum())


def calcular_total_pedidos(df: pd.DataFrame) -> int:
    return int(df["pedido_id"].nunique())


def agrupar_receita_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    """Agrupa a receita por mês para alimentar o gráfico de evolução."""
    agrupado = df.groupby("mes")["receita"].sum().sort_index()
    return agrupado.to_frame(name="Receita")
