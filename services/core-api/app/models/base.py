"""Base declarativa do SQLAlchemy, compartilhada por todos os modelos.

As tabelas (contas, sessões, histórico) entram nas Fases 1 e 3 — ver
docs/roadmap.md.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
