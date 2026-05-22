from datetime import date, datetime
from typing import Optional

from sqlmodel import SQLModel, Field


class Encomenda(SQLModel, table=True):
    __tablename__ = "encomendas"

    id: Optional[int] = Field(default=None, primary_key=True)

    # identificação
    titulo: str
    descricao: str

    # inputs do perceptron
    data_entrega: date
    nivel_dificuldade: int
    horas_estimadas: float

    # automático
    data_criacao: datetime = Field(
        default_factory=datetime.utcnow
    )

    # outputs da IA
    score_prioridade: Optional[float] = None
    inviabilidade: Optional[bool] = None

