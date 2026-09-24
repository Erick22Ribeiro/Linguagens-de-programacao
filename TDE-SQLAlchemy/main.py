'''Ponto de entrada da atividade de SQLAlchemy.'''

from database import engine
from nivel1_sql import executar_nivel_1
from nivel2_core import executar_nivel_2
from nivel3_orm import executar_nivel_3


def main() -> None:
    funcionarios = executar_nivel_1(engine)
    print('\nNIVEL 1 - Funcionarios cadastrados')
    print(funcionarios.to_string(index=False))

    relatorio = executar_nivel_2(engine)
    print('\nNIVEL 2 - Media salarial por cargo')
    print(relatorio.to_string(index=False))

    funcionarios_ti = executar_nivel_3(engine)
    print('\nNIVEL 3 - Funcionarios do departamento TI')
    for funcionario in funcionarios_ti:
        print(funcionario)


if __name__ == '__main__':
    main()
