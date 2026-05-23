from sqlalchemy import Column, Integer, String, Float, Date, DateTime
from datetime import datetime
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase): pass

class Encomenda(Base):
    __tablename__ = "encomendas"
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String, nullable=False)
    descricao = Column(String, nullable=False)
    tipo_bolo = Column(String, nullable=False)
    data_entrega = Column(Date, nullable=False)
    dias_para_entrega = Column(Integer)
    data_criacao = Column(DateTime, default=datetime.now)
    cliente = Column(String, nullable=False)
    score_prioridade = Column(Float, nullable=True)     
    inviabilidade = Column(Integer, nullable=True)   
    nivel_dificuldade = Column(Integer, nullable=True)