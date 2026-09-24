'''Nivel 3: persistencia e consultas orientadas a objetos.'''

from sqlalchemy import inspect, select, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from models import Base, Departamento, FuncionarioORM


def preparar_schema_orm(engine: Engine) -> None:
    Base.metadata.create_all(engine)

    # create_all nao altera a tabela criada no nivel 1. Esta pequena migracao
    # adiciona a coluna necessaria para o relacionamento ORM.
    nomes_das_colunas = {
        coluna['name']
        for coluna in inspect(engine).get_columns('funcionarios')
    }
    if 'departamento_id' not in nomes_das_colunas:
        with engine.begin() as conn:
            conn.execute(text('''
                ALTER TABLE funcionarios
                ADD COLUMN departamento_id INTEGER
                REFERENCES departamentos(id)
            '''))


def criar_fabrica_sessoes(engine: Engine) -> sessionmaker[Session]:
    return sessionmaker(bind=engine)


def criar_departamento_ti() -> Departamento:
    departamento = Departamento(nome='TI')
    departamento.funcionarios.extend([
        FuncionarioORM(
            nome='Diego Alves',
            cargo='Desenvolvedor Pleno',
            salario=6200.00,
        ),
        FuncionarioORM(
            nome='Elisa Rocha',
            cargo='Analista de Sistemas',
            salario=5800.00,
        ),
    ])
    return departamento


def salvar_departamento(
    sessao: Session,
    departamento: Departamento,
) -> None:
    sessao.add(departamento)
    sessao.commit()


def listar_funcionarios_por_departamento(
    sessao: Session,
    nome_departamento: str,
) -> list[FuncionarioORM]:
    consulta = (
        select(FuncionarioORM)
        .join(FuncionarioORM.departamento)
        .where(Departamento.nome == nome_departamento)
        .order_by(FuncionarioORM.nome)
    )
    return list(sessao.execute(consulta).scalars().all())


def executar_nivel_3(engine: Engine) -> list[FuncionarioORM]:
    preparar_schema_orm(engine)
    SessionLocal = criar_fabrica_sessoes(engine)
    sessao = SessionLocal()

    try:
        departamento_ti = criar_departamento_ti()
        salvar_departamento(sessao, departamento_ti)
        return listar_funcionarios_por_departamento(sessao, 'TI')
    finally:
        sessao.close()
