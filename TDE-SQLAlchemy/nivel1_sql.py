'''Nivel 1: operacoes em SQL puro, sempre parametrizadas.'''

from typing import TypedDict

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine


class DadosFuncionario(TypedDict):
    nome: str
    cargo: str
    salario: float


CRIAR_TABELA_FUNCIONARIOS = text('''
    CREATE TABLE IF NOT EXISTS funcionarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cargo TEXT NOT NULL,
        salario REAL NOT NULL
    )
''')

INSERIR_FUNCIONARIO = text('''
    INSERT INTO funcionarios (nome, cargo, salario)
    VALUES (:nome, :cargo, :salario)
''')

CONSULTAR_FUNCIONARIOS = text('''
    SELECT id, nome, cargo, salario
    FROM funcionarios
    ORDER BY id
''')


def criar_tabela_funcionarios(engine: Engine) -> None:
    with engine.begin() as conn:
        conn.execute(CRIAR_TABELA_FUNCIONARIOS)


def inserir_funcionario(
    engine: Engine,
    dados: DadosFuncionario,
) -> None:
    with engine.begin() as conn:
        conn.execute(INSERIR_FUNCIONARIO, dados)


def consultar_funcionarios(engine: Engine) -> pd.DataFrame:
    with engine.connect() as conn:
        return pd.read_sql_query(CONSULTAR_FUNCIONARIOS, conn)


def executar_nivel_1(engine: Engine) -> pd.DataFrame:
    dados_formulario: DadosFuncionario = {
        'nome': 'Ana Silva',
        'cargo': 'Desenvolvedor J\u00fanior',
        'salario': 3500.00,
    }

    criar_tabela_funcionarios(engine)
    inserir_funcionario(engine, dados_formulario)
    return consultar_funcionarios(engine)
