import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from rooms import RoomManager
from datetime import datetime

app = FastAPI(title="Chat com Salas")
mgr = RoomManager()

@app.get("/salas", tags=["Salas"])
def listar_salas(): return mgr.list_rooms()

@app.get("/salas/{sala}/historico", tags=["Salas"])
def historico(sala: str): return mgr.get_or_create(sala).history[-50:]

@app.websocket("/ws/{sala}/{username}")
async def ws(websocket: WebSocket, sala: str, username: str):
    room = mgr.get_or_create(sala)
    await room.join(websocket, username)
    try:
        while True:
            text = await websocket.receive_text()
            msg = {"type":"message","from":username,"text":text,"ts":datetime.now().isoformat()}
            room.history.append(msg)
            await room.broadcast(msg)
    except WebSocketDisconnect:
        room.leave(username)
        await room.broadcast({"type":"system","text":f"{username} saiu","ts":datetime.now().isoformat()})
