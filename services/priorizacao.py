from services.perceptron import calcular_pedido
from datetime import date, timedelta

HORAS_POR_DIA = 9

TEMPO_PRODUCAO_MAPPING = {"SIMPLES": 2,
                            "CONFEITADO": 6,
                            "CASAMENTO": 12}

def calcular_priorizacao(pedidos):
    """ Realiza a priorização dos pedidos. Ordena eles do maior score para o menor, e em caso de empate, coloca o menor prazo primeiro.
    
    Args: 
        pedidos: objeto pedidos do banco de dados.
    
    Returns:
        lista_ordenada: lista dos pedidos ordenada por prioridade.
    """
    lista_com_scores = []

    for pedido in pedidos:
        resultado = calcular_pedido(pedido.tipo_bolo, pedido.data_entrega)
        resultado["id"]        = pedido.id
        resultado["cliente"]   = pedido.cliente
        resultado["tipo_bolo"] = pedido.tipo_bolo
        resultado["data_entrega"]   = pedido.data_entrega
        resultado["tempo_producao"] = TEMPO_PRODUCAO_MAPPING[pedido.tipo_bolo.upper()]

        lista_com_scores.append(resultado)

    lista_ordenada = sorted(lista_com_scores, key=lambda x: (-x["score"], x["dias_restantes"]))

    return lista_ordenada


def gerar_alertas(pedidos_priorizados):
    """
    Args:
        pedidos_priorizados: lista ordenada com os pedidos priorizados.

    Returns:
        alertas [List]: Lista de todos os pedidos em alerta.
    """

    alertas = []

    for pedido in pedidos_priorizados:

        if pedido["inviabilidade"] == 1:
            alertas.append({"id": pedido["id"],
                       "cliente": pedido["cliente"],
                       "mensagem": f"Risco de atraso ⚠️ - Pedido de {pedido['cliente']} vence em {pedido['dias_restantes']}, mas exige maior tempo de produção."})
            
    return alertas


def distribuir_pedidos(pedidos_priorizados):
    """ Realiza a distribuição dos pedidos entre os dias da semana.

    Args: pedidos_priorizados: lista com os pedidos ordenados já priorizados.

    Returns:
        cronograma: lista com os pedidos e cronograma de início para cada pedido.
    """

    dia_atual = date.today()
    horas_usadas = 0
    cronograma = []

    for pedido in pedidos_priorizados:
        dia_inicio = dia_atual
        horas_restantes = pedido["tempo_producao"]

        while horas_restantes > 0:
            agenda_hoje = HORAS_POR_DIA - horas_usadas

            if agenda_hoje <= 0:
                dia_atual = dia_atual + timedelta(days=1)
                horas_usadas = 0
                agenda_hoje = HORAS_POR_DIA

            produzido = min(horas_restantes, agenda_hoje)
            horas_usadas = horas_usadas + produzido
            horas_restantes = horas_restantes - produzido

        cronograma.append({"cliente": pedido["cliente"],
            "tipo_bolo": pedido["tipo_bolo"],
            "iniciar_em": dia_inicio,
            "horas_necessarias": pedido["tempo_producao"],
            "data_entrega": pedido["data_entrega"]})

    return cronograma
    