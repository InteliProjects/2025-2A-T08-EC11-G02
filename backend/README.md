# Prediction API Backend

Backend modular em Sanic para servir modelo de predição .h5 com mock para desenvolvimento.

## Estrutura

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── config.py            # Configurações
│   ├── routes/
│   │   ├── health.py        # GET /health
│   │   └── predict.py       # POST /predict
│   ├── models/
│   │   └── model_loader.py  # Carregador do modelo
│   └── schemas/
│       └── prediction.py    # Schemas Pydantic
├── requirements.txt
├── .env.example
└── README.md
```

## Setup

1. **Instalar dependências**:
```bash
cd backend
pip install -r requirements.txt
```

2. **Configurar environment**:
```bash
cp .env.example .env
# Edite .env conforme necessário
```

3. **Rodar servidor**:
```bash
python -m app.main
```

Servidor estará rodando em `http://0.0.0.0:8000`

## Endpoints

### Root
```bash
GET /
```
Retorna informações sobre a API.

### Health Check
```bash
GET /health
```

Response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "model_type": "mock"
}
```

### Prediction
```bash
POST /predict
Content-Type: application/json

{
  "feature1": 1.5,
  "feature2": 2.3
}
```

Response:
```json
{
  "prediction": 1.82
}
```

## Testando

### cURL
```bash
# Health check
curl http://localhost:8000/health

# Prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"feature1": 1.5, "feature2": 2.3}'
```

### Python
```python
import requests

# Health check
response = requests.get("http://localhost:8000/health")
print(response.json())

# Prediction
response = requests.post(
    "http://localhost:8000/predict",
    json={"feature1": 1.5, "feature2": 2.3}
)
print(response.json())
```

## Modo Mock vs Real

### Mock (desenvolvimento)
No `.env`:
```
USE_MOCK=True
```

O mock faz uma operação simples: `feature1 * 0.6 + feature2 * 0.4`

### Real (produção)
1. Coloque seu modelo `.h5` no path configurado
2. No `.env`:
```
USE_MOCK=False
MODEL_PATH=models/seu_modelo.h5
```

O servidor tentará carregar o modelo real. Se falhar, volta automaticamente para o mock.

## Configurações

Todas as configurações podem ser definidas via variáveis de ambiente ou `.env`:

- `HOST`: Host do servidor (default: 0.0.0.0)
- `PORT`: Porta do servidor (default: 8000)
- `DEBUG`: Modo debug (default: False)
- `MODEL_PATH`: Caminho do modelo .h5 (default: models/model.h5)
- `USE_MOCK`: Usar modelo mock (default: True)
- `NUM_FEATURES`: Número de features (default: 2)

## Adicionando Features

Para adicionar mais features:

1. Atualizar `NUM_FEATURES` no `.env`
2. Modificar `PredictionRequest` em `schemas/prediction.py`
3. Ajustar `ModelLoader.predict()` em `models/model_loader.py`

## Logging

Logs estruturados são gerados automaticamente. Em modo DEBUG, logs mais detalhados são exibidos.

