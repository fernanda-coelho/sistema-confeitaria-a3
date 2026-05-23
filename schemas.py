from datetime import date, datetime
from pydantic import BaseModel, Field
from typing import Optional

class EncomendaCreate(BaseModel):
    titulo: str = Field(..., min_length=1)
    descricao: str = Field(..., min_length=1)
    data_entrega: date
    tipo_bolo: str = Field(..., pattern="^(simples|confeitado|casamento)$")
    cliente: str = Field(..., min_length=1)


class EncomendaOut(BaseModel):
    id: int
    titulo: str
    descricao: str
    cliente: str
    data_entrega: date
    tipo_bolo: str
    nivel_dificuldade: Optional[int] = None
    dias_para_entrega: int
    data_criacao: datetime
    score_prioridade: Optional[float] = None
    inviabilidade: Optional[bool] = None

    class Config:
        from_attributes = True


class EncomendaUpdate(BaseModel):
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    tipo_bolo: Optional[str] = Field(None, pattern="^(simples|confeitado|casamento)$")
    data_entrega: Optional[date] = None
    cliente: Optional[str] = None