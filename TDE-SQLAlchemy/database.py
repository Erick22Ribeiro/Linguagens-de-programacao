'''Configuracao central da conexao com o banco de dados.'''

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine


DATABASE_URL = 'sqlite:///sistema_rh.db'
engine: Engine = create_engine(DATABASE_URL)
