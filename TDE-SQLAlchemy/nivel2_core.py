'''Nivel 2: definicao e manipulacao de tabelas com SQLAlchemy Core.'''

from collections.abc import Sequence
from typing import TypedDict

import pandas as pd
from sqlalchemy import (
    Column,
    Float,
    Integer,
    MetaData,
    String,
    Table,
    func,
    insert,
    select,
    update,
)
from sqlalchemy.engine import Engine


class DadosProjeto(TypedDict):
    nome: str
    responsavel: str
    orcamento: float


metadata = MetaData()

projetos = Table(
    'projetos',
    metadata,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('nome', String(100), nullable=False),
    Column('responsavel', String(100), nullable=False),
    Column('orcamento', Float, nullable=False),
)

PROJETOS_INICIAIS: list[DadosProjeto] = [
    {
        'nome': 'Portal do Colaborador',
        'responsavel': 'Ana Silva',
        'orcamento': 45000.00,
    },
    {
        'nome': 'Automacao da Folha',
        'responsavel': 'Bruno Souza',
        'orcamento': 72000.00,
    },
    {
        'nome': 'Programa de Treinamentos',
        'responsavel': 'Carla Lima',
        'orcamento': 28000.00,
    },
]


def carregar_tabela_funcionarios(engine: Engine) -> Table:
    return Table('funcionarios', MetaData(), autoload_with=engine)


def criar_tabela_projetos(engine: Engine) -> None:
    metadata.create_all(engine)


def inserir_projetos(
    engine: Engine,
    lista_de_projetos: Sequence[DadosProjeto],
) -> None:
    with engine.begin() as conn:
        conn.execute(insert(projetos), list(lista_de_projetos))


def aplicar_reajuste_salarial(
    engine: Engine,
    cargo: str,
    percentual: float,
) -> None:
    funcionarios = carregar_tabela_funcionarios(engine)
    fator_reajuste = 1 + percentual

    comando = (
        update(funcionarios)
        .where(funcionarios.c.cargo == cargo)
        .values(salario=funcionarios.c.salario * fator_reajuste)
    )
    with engine.begin() as conn:
        conn.execute(comando)


def gerar_relatorio_salarial(engine: Engine) -> pd.DataFrame:
    funcionarios = carregar_tabela_funcionarios(engine)
    consulta = (
        select(
            funcionarios.c.cargo,
            func.avg(funcionarios.c.salario).label('media_salarial'),
        )
        .group_by(funcionarios.c.cargo)
        .order_by(funcionarios.c.cargo)
    )

    with engine.connect() as conn:
        return pd.read_sql_query(consulta, conn)


def executar_nivel_2(engine: Engine) -> pd.DataFrame:
    criar_tabela_projetos(engine)
    inserir_projetos(engine, PROJETOS_INICIAIS)
    aplicar_reajuste_salarial(
        engine,
        cargo='Desenvolvedor J\u00fanior',
        percentual=0.10,
    )
    return gerar_relatorio_salarial(engine)
