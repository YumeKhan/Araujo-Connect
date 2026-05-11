from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Security, Header, HTTPException
from pydantic import BaseModel
import json
import os
import uvicorn

app = FastAPI()
DB_PATH = "database.json"
# Chave de Segurança (X-Araujo-Auth)
API_KEY = "ARJ-PROD-7d8a9b2c-e1f4-4d32-b9a1-f2c3d4e5f6g7"

class SystemUpdate(BaseModel):
    status: str
    label: str
    headline: str
    details: str
    cyber_tip: str
    interval: int

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast_push(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/sync")
async def sync_data():
    if os.path.exists(DB_PATH):
        with open(DB_PATH, "r", encoding="utf-8") as f: return json.load(f)
    return {"status": "Verde", "label": "Normal", "headline": "Sistemas OK", "details": "", "cyber_tip": "", "interval": 15}

@app.post("/broadcast")
async def broadcast(data: SystemUpdate, x_araujo_auth: str = Header(None)):
    if x_araujo_auth != API_KEY:
        raise HTTPException(status_code=403, detail="Chave Inválida")
    
    # Limpa a manchete para evitar texto verticalizado
    data.headline = " ".join(data.headline.split())
    
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data.dict(), f, ensure_ascii=False, indent=4)
    
    # DISPARO EM TEMPO REAL
    await manager.broadcast_push(data.dict())
    return {"message": "Enviado!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)