from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()
clients = []

@app.websocket("/ws")
async def chat(websocket: WebSocket):
    await websocket.accept()

    clients.append(websocket)
    print(f"Client connected. Total clients: {len(clients)}")

    client_ip = websocket.client.host
    client_port = websocket.client.port

    try:
        while True:
            message = await websocket.receive_text()


            # sender information
            formatted_message = f"{client_ip}:{client_port}: {message}"

            for client in clients:
                if client != websocket:
                    await client.send_text(formatted_message)
    
    except WebSocketDisconnect:
        clients.remove(websocket)
        print(f"Client disconnected. Total clients: {len(clients)}")