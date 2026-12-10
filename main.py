
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from threading import Thread
import time

app = FastAPI()
statuses = ["received", "cooking", "ready"]
orders = {f"ORD{i}": {"status": "received", "updated_at": time.time()} for i in range(1, 51)}

def simulator():
    index = 0
    while True:
        time.sleep(1)
        index = (index + 1) % 3
        for order in orders.values():
            order["status"] = statuses[index]
            order["updated_at"] = time.time()

Thread(target=simulator, daemon=True).start()

@app.get("/")
def home():
    return {"message": "CampusEats is running", "orders": 50}

@app.get("/status")
def get_status(order_id: str = "ORD1"):
    if order_id not in orders:
        return {"error": "Order not found"}
    return {"order_id": order_id, **orders[order_id]}

@app.get("/stream")
def stream_status(order_id: str = "ORD1", events: int = 3):
    if order_id not in orders:
        return {"error": "Order not found"}

    def generate():
        current = orders[order_id]["status"]
        yield f"data: {current}\n\n"
        sent = 1
        while sent < events:
            time.sleep(0.05)
            new_status = orders[order_id]["status"]
            if new_status != current:
                current = new_status
                yield f"data: {current}\n\n"
                sent += 1

    return StreamingResponse(generate(), media_type="text/event-stream")
