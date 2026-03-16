from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles

from .orchestrator import Orchestrator
from .services.telegram_bot import send_message
from .config import TELEGRAM_ALLOWED_CHAT_ID

app = FastAPI()
orch = Orchestrator()

app.mount("/app/generated", StaticFiles(directory="app/generated"), name="generated")


@app.post("/telegram_webhook")
async def telegram_webhook(req: Request):
    data = await req.json()

    message = data.get("message", {})
    text = message.get("text", "")
    chat_id = message.get("chat", {}).get("id")

    if str(chat_id) != TELEGRAM_ALLOWED_CHAT_ID:
        return {"status": "ignored"}

    if text.startswith("/post"):
        prompt = text.replace("/post", "").strip()
        result = orch.create_and_publish(prompt)
        send_message(chat_id, f"Posted:\n{result['text']}")
    #quick test
    send_message(chat_id, f"I received: {text}")    

    return {"status": "ok"}