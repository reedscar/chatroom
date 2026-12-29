import asyncio
from websockets.asyncio.client import connect

async def receive_messages(ws):
    try:
        async for message in ws:
            print(f"\nReceived: {message}")
    except Exception as e:
        print(f"Receive error: {e}")

async def send_messages(ws):
    while True:
        text = await asyncio.to_thread(input, "> ")

        if text == "/quit":
            break
        
        await ws.send(text)

async def main():
    async with connect("ws://127.0.0.1:8000/ws") as ws:
        print("Connected! Type /quit to leave.")
        
        receiver = asyncio.create_task(receive_messages(ws))

        await send_messages(ws)

        receiver.cancel()

asyncio.run(main())