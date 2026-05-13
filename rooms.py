from fastapi import WebSocket
from datetime import datetime
from collections import defaultdict

class Room:
    def __init__(self, name: str):
        self.name = name
        self.connections: dict[str, WebSocket] = {}
        self.history: list[dict] = []

    async def join(self, ws: WebSocket, username: str):
        await ws.accept()
        self.connections[username] = ws
        msg = {"type":"system","text":f"{username} entrou na sala","ts":datetime.now().isoformat()}
        self.history.append(msg)
        await self.broadcast(msg)

    def leave(self, username: str):
        self.connections.pop(username, None)

    async def broadcast(self, msg: dict, exclude: str | None = None):
        import json
        dead = []
        for user, ws in self.connections.items():
            if user == exclude: continue
            try: await ws.send_text(json.dumps(msg, ensure_ascii=False))
            except: dead.append(user)
        for u in dead: self.leave(u)

class RoomManager:
    def __init__(self): self.rooms: dict[str, Room] = {}
    def get_or_create(self, name: str) -> Room:
        if name not in self.rooms: self.rooms[name] = Room(name)
        return self.rooms[name]
    def list_rooms(self): return [{"nome":n,"usuarios":len(r.connections)} for n,r in self.rooms.items()]
