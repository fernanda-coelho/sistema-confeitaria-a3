from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Dict, List
import itertools

from services.priorizacao import calcular_priorizacao, distribuir_pedidos, gerar_alertas
from schemas import EncomendaCreate, EncomendaOut
from types import SimpleNamespace



app = FastAPI(title="API de Encomendas (FastAPI)", version="1.0.0")

# "Banco" em memória
DB: Dict[int, dict] = {}
id_counter = itertools.count(1)

def calcular_dias_para_entrega(data_entrega: date) -> int:
    hoje = date.today()
    return (data_entrega - hoje).days


@app.post("/encomendas", response_model=EncomendaOut, status_code=201)
def criar_encomenda(payload: EncomendaCreate):
    novo_id = next(id_counter)
    data_criacao = datetime.now()

    dias_para_entrega = calcular_dias_para_entrega(payload.data_entrega)

    registro = {
        "id": novo_id,
        "titulo": payload.titulo,
        "descricao": payload.descricao,
        "tipo_bolo": payload.tipo_bolo,
        "data_entrega": payload.data_entrega,
        "dias_para_entrega": dias_para_entrega,
        "data_criacao": data_criacao,
        "cliente": payload.cliente
    }

    DB[novo_id] = registro
    return registro


@app.get("/encomendas/priorizadas")
def listar_encomendas_priorizadas():
    if not DB:
        raise HTTPException(status_code=404, detail="Nenhuma encomenda cadastrada")
    
    pedidos = [SimpleNamespace(**registro) for registro in DB.values()]

    pedidos_priorizados = calcular_priorizacao(pedidos)
    cronograma = distribuir_pedidos(pedidos_priorizados)
    alertas = gerar_alertas(pedidos_priorizados)

    return {
        "cronograma": cronograma,
        "alertas": alertas
    }


@app.delete("/encomendas/{id}", status_code=200)
def deletar_encomenda(id: int):
    if id not in DB:
        raise HTTPException(status_code=404, detail="Encomenda não encontrada")

    del DB[id]
    return {"message": "Encomenda excluída com sucesso"}
