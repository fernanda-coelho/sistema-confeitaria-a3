# 🎂 Priorix IA — Sistema de Gestão de Confeitaria

Sistema de gestão de encomendas para confeitarias com **motor de inteligência artificial** baseado em Perceptron de Camada Única para priorização automática de pedidos.

> Projeto desenvolvido para a disciplina de Inteligência Artificial.

---

## 🧠 Como a IA funciona

O motor usa um **Perceptron de Camada Única** — o modelo mais simples de neurônio artificial — para calcular a prioridade de cada pedido com base em três critérios:

| Input | Critério | Escala |
|---|---|---|
| x1 | Urgência (dias até a entrega) | Curto ≤3 dias, Médio 4–12, Longo ≥13 |
| x2 | Dificuldade (tipo do bolo) | Simples=1, Confeitado=2, Casamento=3 |
| x3 | Inviabilidade (cabe no prazo?) | Viável=0, Inviável=1 |

**Fórmula do Perceptron:**
```
Score = (x1_norm × 4) + (x2_norm × 3) + (x3_norm × 8)
```

Os inputs são normalizados via **Min-Max Scaler** antes de multiplicar pelos pesos, garantindo que os três critérios tenham influência equilibrada. Os pesos foram definidos pelo grupo:
- `w=8` para inviabilidade — risco de atraso é o critério mais crítico
- `w=4` para urgência — prazo curto importa, mas menos que inviabilidade
- `w=3` para dificuldade — a dificuldade é importante mas menos dentre os outros

---

## 🗂️ Estrutura do Projeto

```
confeitaria/
├── main.py              ← API FastAPI (rotas)
├── models.py            ← Tabelas do banco (SQLAlchemy)
├── schemas.py           ← Validação dos dados (Pydantic)
├── database.py          ← Conexão com o SQLite
├── services/
│   └── perceptron.py    ← Motor de IA
└── confeitaria.db       ← Banco de dados (gerado automaticamente)
```

---

## ⚙️ Como executar

### 1. Pré-requisitos

- Python 3.11 ou superior instalado
- Ter o `pip` disponível no terminal

Verifique com:
```bash
python --version
pip --version
```

### 2. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/priorix-ia.git
cd priorix-ia
```

### 3. Criar ambiente virtual (recomendado)

```bash
# Criar
python -m venv venv

# Ativar no Windows
venv\Scripts\activate

# Ativar no Mac/Linux
source venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

### 5. Executar o servidor

```bash
uvicorn main:app --reload
```

Você verá no terminal:
```
INFO: Uvicorn running on http://127.0.0.1:8000
```

### 6. Acessar a documentação interativa

Abra no navegador:
```
http://127.0.0.1:8000/docs
```

> O banco de dados `confeitaria.db` é criado automaticamente na primeira execução. Não precisa configurar nada.

---

## 🛣️ Rotas da API

| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/encomendas` | Cadastrar novo pedido |
| `GET` | `/encomendas` | Listar todos os pedidos |
| `GET` | `/encomendas/{id}` | Detalhar um pedido |
| `GET` | `/encomendas/priorizadas` | Cronograma priorizado + alertas |
| `PUT` | `/encomendas/{id}` | Atualizar pedido |
| `DELETE` | `/encomendas/{id}` | Deletar pedido |

---

## 🧪 Exemplos de uso

### Cadastrar um pedido

`POST /encomendas`

```json
{
  "titulo": "Bolo de Casamento VIP",
  "descricao": "Três andares, flores naturais",
  "cliente": "Mariana Souza",
  "tipo_bolo": "casamento",
  "data_entrega": "2026-05-24"
}
```

> `tipo_bolo` aceita apenas: `simples`, `confeitado` ou `casamento`

### Resposta do cronograma priorizado

`GET /encomendas/priorizadas`

```json
{
  "cronograma": [
    {
      "cliente": "Mariana Souza",
      "tipo_bolo": "casamento",
      "iniciar_em": "2026-05-23",
      "horas_necessarias": 12,
      "data_entrega": "2026-05-24"
    }
  ],
  "alertas": [
    {
      "cliente": "Mariana Souza",
      "mensagem": "Risco de atraso ⚠️ - Pedido de Mariana Souza vence em 1 dias, mas exige maior tempo de produção."
    }
  ]
}
```

---

## 📦 Dependências

| Biblioteca | Uso |
|---|---|
| `fastapi` | Framework da API |
| `uvicorn` | Servidor HTTP |
| `sqlalchemy` | ORM e banco de dados |
| `pydantic` | Validação dos dados |

---

## 👩‍💻 Tecnologias

- **Python 3.11**
- **FastAPI** — API REST
- **SQLite** — Banco de dados
- **SQLAlchemy** — ORM
- **Perceptron de Camada Única** — Algoritmo de IA

---

## 👥 Equipe

Desenvolvido por Fernanda, Carlos Daniel, Rayssa, Adriel, Thiago e Lucas para a disciplina de Inteligência Artificial.
