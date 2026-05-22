from datetime import date, datetime

DIFICULDADE_MAPPING = {"SIMPLES": 1,
                        "CONFEITADO": 2,
                        "CASAMENTO": 3}
    
TEMPO_PRODUCAO_MAPPING = {"SIMPLES": 2,
                            "CONFEITADO": 6,
                            "CASAMENTO": 12}

HORAS_POR_DIA = 9

PERCEPTRON_MAPPING = {
    "URGENCIA_MIN": 1,
    "URGENCIA_MAX": 3,
    "DIFIC_MIN": 1,
    "DIFIC_MAX": 3,
    "INVIAB_MIN": 0,
    "INVIAB_MAX": 1,
    "PESO_URG": 4,
    "PESO_DIFICULDADE": 3,
    "PESO_INVIABILIDADE": 8
}



def calcular_urgencia(data_entrega: date):
    """ Calcula a urgência de um pedido.
    Args: 
        data_entrega: Data de entrega do pedido.

    Returns:
        dias_restantes: Dias até a entrega.
        urgencia: Nível de urgência daquele pedido com base na data (1 - longo prazo, 2 - médio prazo, 3 - curto prazo)
    
    """

    dias_restantes = data_entrega - date.today()
    dias_restantes = dias_restantes.days

    if dias_restantes <= 3:
        urgencia = 3
    
    elif dias_restantes <= 12:
        urgencia = 2
    
    else:
        urgencia = 1


    return dias_restantes, urgencia


def mapear_dificuldade(tipo_bolo: str):
    """ Define o nível de dificuldade do pedido e o tempo de produção necessário.

    Args:
        tipo_bolo: tipo do bolo que será produzido (simples, confeitado, casamento)

    Returns:
        nivel_dificuldade: nível de dificuldade do pedido
        tempo_producao: tempo de produção do pedido
    
    """

    tipo_bolo = tipo_bolo.strip().upper()

    if tipo_bolo not in DIFICULDADE_MAPPING:
        raise ValueError(f"Tipo de bolo inválido.")
    
    nivel_dificuldade = DIFICULDADE_MAPPING[tipo_bolo]
    tempo_producao = TEMPO_PRODUCAO_MAPPING[tipo_bolo]

    return nivel_dificuldade, tempo_producao


def calcular_inviabilidade(tempo_producao: int, dias_restantes: int):
    """ Calcula a inviabilidade do pedido.

    Args: 
        tempo_producao: tempo de produção do pedido
        dias_restantes: dias até a entrega

    Returns:
        0: viável
        1: inviável
    """

    horas_disponiveis = dias_restantes * HORAS_POR_DIA

    if tempo_producao <= horas_disponiveis:
        inviabilidade = 0
    else:
        inviabilidade = 1
    
    return inviabilidade

def normalizar(x: int, x_min: int, x_max: int):
    """ Função para normalizar o valor para os pesos ficarem equilibrados, já que possuem faixas diferentes (0-3, 0-1)
    
    Args:
        x: valor real
        x_min: valor mínimo que x pode ter
        x_max: valor máximo que x pode ter

    Returns:
        valor_normalizado: valor normalizado

    """
    valor_normalizado = (x - x_min) / (x_max - x_min)

    return valor_normalizado


def score_perceptron(urgencia: int, nivel_dificuldade: int, inviabilidade: int):
    """ Cálculo do score - perceptron.

    Args: 
        urgencia: nível de urgência já calculado (1 - 3)
        nivel_dificuldade: nivel de dificuldade calculada (1 - 3)
        inviabilidade: inviabilidade calculada (0 - 1)
    
    Returns:
        score: resultado do cálculo do Perceptron, score do pedido.
    """

    urgencia_normalizado = normalizar(urgencia, PERCEPTRON_MAPPING["URGENCIA_MIN"], PERCEPTRON_MAPPING["URGENCIA_MAX"]) 

    dificuldade_normalizada = normalizar(nivel_dificuldade, PERCEPTRON_MAPPING["DIFIC_MIN"], PERCEPTRON_MAPPING["DIFIC_MAX"])

    inviabilidade_normalizada = normalizar(inviabilidade, PERCEPTRON_MAPPING["INVIAB_MIN"], PERCEPTRON_MAPPING["INVIAB_MAX"])

    score = (urgencia_normalizado * PERCEPTRON_MAPPING["PESO_URG"]) + (dificuldade_normalizada * PERCEPTRON_MAPPING["PESO_DIFICULDADE"]) + (inviabilidade_normalizada * PERCEPTRON_MAPPING["PESO_INVIABILIDADE"])

    return score


def calcular_pedido(tipo_bolo: str, data_entrega: date):
    """Orquestra o cálculo completo de um pedido.

    Args:
        tipo_bolo: tipo do bolo (simples, confeitado ou casamento)
        data_entrega: data limite de entrega

    Returns:
        dict com dias_restantes, urgencia, dificuldade, inviabilidade e score
    """

    dificuldade, tempo_producao = mapear_dificuldade(tipo_bolo)

    dias_restantes, urgencia = calcular_urgencia(data_entrega)

    inviabilidade = calcular_inviabilidade(tempo_producao, dias_restantes)

    score = score_perceptron(urgencia, dificuldade, inviabilidade)

    return {"dias_restantes": dias_restantes,
            "urgencia": urgencia,
            "dificuldade": dificuldade,
            "inviabilidade": inviabilidade,
            "score": score,
            "tempo_producao": tempo_producao }


