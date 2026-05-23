from fastapi import FastAPI, HTTPException
from datetime import date
from typing import List
from fastapi.middleware.cors import CORSMiddleware


from services.priorizacao import calcular_priorizacao, distribuir_pedidos, gerar_alertas
from services.perceptron import calcular_pedido
from schemas import EncomendaCreate, EncomendaOut, EncomendaUpdate

from sqlalchemy.orm import Session
from fastapi import Depends
from database.database import get_db
from database.models import Encomenda as EncomendaModel


app = FastAPI(title="API de Encomendas (FastAPI)", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def calcular_dias_para_entrega(data_entrega: date) -> int:
    hoje = date.today()
    return (data_entrega - hoje).days


@app.post("/encomendas", response_model=EncomendaOut, status_code=201)
def criar_encomenda(payload: EncomendaCreate, db: Session = Depends(get_db)):

    dias_para_entrega = calcular_dias_para_entrega(payload.data_entrega)

    resultado = calcular_pedido(payload.tipo_bolo, payload.data_entrega)

    registro = EncomendaModel(
        titulo=payload.titulo,
        descricao=payload.descricao,
        cliente=payload.cliente,
        tipo_bolo=payload.tipo_bolo,
        data_entrega=payload.data_entrega,
        dias_para_entrega=dias_para_entrega,
        score_prioridade = resultado["score"],
        inviabilidade = resultado["inviabilidade"],
        nivel_dificuldade = resultado ["dificuldade"]
    )

    db.add(registro)
    db.commit()
    db.refresh(registro)

    return registro


@app.get("/encomendas/priorizadas")
def listar_encomendas_priorizadas(db: Session = Depends(get_db)):

    pedidos = db.query(EncomendaModel).all()

    if not pedidos:
        raise HTTPException(status_code=404, detail="Nenhuma encomenda cadastrada")

    pedidos_priorizados = calcular_priorizacao(pedidos)
    cronograma = distribuir_pedidos(pedidos_priorizados)
    alertas = gerar_alertas(pedidos_priorizados)

    return {
        "cronograma": cronograma,
        "alertas": alertas
    }


@app.delete("/encomendas/{id}", status_code=200)
def deletar_encomenda(id: int, db: Session = Depends(get_db)):

    pedido = db.query(EncomendaModel).where(EncomendaModel.id == id).first()

    if not pedido:
        raise HTTPException(status_code=404, detail="Encomenda não encontrada")

    db.delete(pedido)
    db.commit()
    return {"message": "Encomenda excluída com sucesso"}


@app.get("/encomendas/{id}", response_model=EncomendaOut)
def detalhar_encomenda(id: int, db: Session = Depends(get_db)):

    pedido = db.query(EncomendaModel).where(EncomendaModel.id == id).first()

    if not pedido:
        raise HTTPException(status_code=404, detail="Encomenda não encontrada")

    return pedido


@app.get("/encomendas", response_model=List[EncomendaOut])
def listar_encomendas(db: Session = Depends(get_db)):

    pedidos = db.query(EncomendaModel).all()

    if not pedidos:
        raise HTTPException(status_code=404, detail="Nenhuma encomenda cadastrada")

    return pedidos


@app.put("/encomendas/{id}", response_model=EncomendaOut)
def atualizar_encomenda(id: int, payload: EncomendaUpdate, db: Session = Depends(get_db)):

    pedido = db.query(EncomendaModel).where(EncomendaModel.id == id).first()

    if not pedido:
        raise HTTPException(status_code=404, detail="Encomenda não encontrada")
    
    if payload.titulo is not None:
        pedido.titulo = payload.titulo
    if payload.descricao is not None:
        pedido.descricao = payload.descricao
    if payload.tipo_bolo is not None:
        pedido.tipo_bolo = payload.tipo_bolo
    if payload.data_entrega is not None:
        pedido.data_entrega = payload.data_entrega
    if payload.cliente is not None:
        pedido.cliente = payload.cliente


    db.commit()
    db.refresh(pedido)

    return pedido
