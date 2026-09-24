"""Dashboard de Vendas - painel de BI interativo em Streamlit.

Ponto de entrada do app: cuida apenas de layout e interação, delegando
carregamento de dados (src/data_loader.py) e cálculo de métricas
(src/metrics.py) para módulos dedicados.
"""

import streamlit as st

from src.data_loader import carregar_dados, filtrar_por_categoria
from src.metrics import (
    agrupar_receita_por_mes,
    calcular_receita_total,
    calcular_total_pedidos,
)

st.set_page_config(page_title="Dashboard de Vendas", layout="wide")

# Fase 1: título principal e carregamento otimizado dos dados
st.title("Dashboard de Vendas")

df = carregar_dados()

# Fase 2: filtros laterais
st.sidebar.title("Filtros")
lista_de_categorias = sorted(df["categoria"].unique())
categorias_selecionadas = st.sidebar.multiselect(
    "Selecione as Categorias",
    options=lista_de_categorias,
    default=lista_de_categorias,
)

df_filtrado = filtrar_por_categoria(df, categorias_selecionadas)

# Fase 3: métricas em destaque
col1, col2 = st.columns([1, 1])

receita_calculada = calcular_receita_total(df_filtrado)
total_pedidos = calcular_total_pedidos(df_filtrado)

with col1:
    st.metric(label="Receita Total", value=f"R$ {receita_calculada:,.2f}")

with col2:
    st.metric(label="Total de Pedidos", value=total_pedidos)

# Abas de navegação: evolução mensal e tabela de dados
aba1, aba2 = st.tabs(["Evolução Mensal", "Tabela de Dados"])

with aba1:
    dados_agrupados = agrupar_receita_por_mes(df_filtrado)
    st.area_chart(dados_agrupados)

with aba2:
    st.dataframe(df_filtrado, use_container_width=True)
    st.download_button(
        label="Baixar dados filtrados (CSV)",
        data=df_filtrado.to_csv(index=False).encode("utf-8"),
        file_name="vendas_filtradas.csv",
        mime="text/csv",
    )
