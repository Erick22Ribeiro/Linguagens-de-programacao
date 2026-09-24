'''Modelos ORM e seus relacionamentos.'''

from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import (
    Mapped,
    declarative_base,
    mapped_column,
    relationship,
)


Base = declarative_base()


class Departamento(Base):
    __tablename__ = 'departamentos'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    funcionarios: Mapped[list['FuncionarioORM']] = relationship(
        back_populates='departamento',
        cascade='all, delete-orphan',
    )

    def __repr__(self) -> str:
        return f'Departamento(id={self.id}, nome={self.nome!r})'


class FuncionarioORM(Base):
    __tablename__ = 'funcionarios'
    __table_args__ = {'extend_existing': True}

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    cargo: Mapped[str] = mapped_column(String(100), nullable=False)
    salario: Mapped[float] = mapped_column(Float, nullable=False)
    departamento_id: Mapped[int | None] = mapped_column(
        ForeignKey('departamentos.id'),
        nullable=True,
    )
    departamento: Mapped[Departamento | None] = relationship(
        back_populates='funcionarios'
    )

    def __repr__(self) -> str:
        return (
            f'FuncionarioORM(id={self.id}, nome={self.nome!r}, '
            f'cargo={self.cargo!r}, salario={self.salario:.2f})'
        )
