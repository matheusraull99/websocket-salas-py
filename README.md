# Chat com Salas WebSocket

> 🔴 Sênior — Chat em tempo real com múltiplas salas, histórico e persistência em memória

## Diagrama

```mermaid
flowchart TD
    A([ws/sala1/alice]) --> B[RoomManager.get_or_create]
    B --> C[Room sala1]
    C --> D[Room.join — aceitar WS]
    D --> E[Broadcast: alice entrou]
    F([ws/sala1/bob]) --> B
    G[alice envia mensagem] --> H[Room.broadcast]
    H --> I[bob recebe]
    J([GET /salas]) --> K[Listar salas ativas]
    L([GET /salas/sala1/historico]) --> M[Últimas 50 mensagens]
```

## Tecnologias

- Python 3.11+
- FastAPI WebSocket
- Uvicorn

## Como usar

```bash
pip install -r requirements.txt
uvicorn main:app --reload
# Conectar: ws://localhost:8000/ws/{sala}/{username}
```

## Estrutura

```
websocket-salas-py/
├── main.py
├── rooms.py
└── requirements.txt
```
