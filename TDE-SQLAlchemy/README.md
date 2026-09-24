# Sistema de RH com SQLAlchemy

Atividade pratica organizada por responsabilidade e dividida em tres niveis:
SQL seguro, SQLAlchemy Core e ORM.

## Estrutura

```text
TDE-SQLAlchemy/
|-- database.py      # Configuracao do engine
|-- nivel1_sql.py    # SQL puro e consulta com Pandas
|-- nivel2_core.py   # Tabelas e operacoes com SQLAlchemy Core
|-- models.py        # Classes e relacionamentos ORM
|-- nivel3_orm.py    # Sessoes, persistencia e consultas ORM
|-- main.py          # Ponto de entrada e apresentacao
|-- requirements.txt
|-- README.md
```

Cada funcao possui uma responsabilidade especifica. O `main.py` apenas
coordena os tres niveis e exibe seus resultados.

## Como executar

```powershell
cd TDE-SQLAlchemy
python -m pip install -r requirements.txt
python main.py
```

O programa cria o banco local `sistema_rh.db`.

## Nivel 1: SQL puro com seguranca

O modulo `nivel1_sql.py` cria a tabela `funcionarios`, insere os dados
simulados de um formulario com placeholders e retorna a consulta como um
`DataFrame` do Pandas.

## Nivel 2: SQLAlchemy Core

O modulo `nivel2_core.py` define a tabela `projetos`, realiza o bulk insert,
aplica o reajuste salarial e gera o relatorio de media salarial por cargo.

## Nivel 3: ORM

O arquivo `models.py` possui apenas as classes `Departamento` e
`FuncionarioORM`. O modulo `nivel3_orm.py` prepara o schema, gerencia a
sessao, persiste os objetos e consulta os funcionarios do departamento de TI.

## Por que nao concatenar strings no SQL?

Uma entrada concatenada pode alterar a estrutura do comando. Um atacante pode
inserir aspas e outros trechos de SQL para ler, modificar ou apagar dados. Isso
e uma **injecao SQL**.

Placeholders como `:nome` e `:cargo` enviam o comando e os valores
separadamente. Assim, a entrada e tratada apenas como dado e nunca como SQL
executavel. A parametrizacao tambem cuida da conversao e do escape dos tipos.
