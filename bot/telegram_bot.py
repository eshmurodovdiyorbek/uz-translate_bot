import os
from contextlib import asynccontextmanager

import requests
from fastapi import FastAPI , Request
from dotenv import load_dotenv

from services import (language_menu,
                      choose_language_message,
                      welcome_message,
                      first_name,
                      last_name)
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
PUBLIC_URL = os.getenv("PUBLIC_URL")
BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

@asynccontextmanager
async def lifespan(app: FastAPI):

    if PUBLIC_URL:
        webhook_url = f"{PUBLIC_URL.rstrip('/')}/webhook"
        response = requests.get(
            f"{BASE_URL}/setWebhook",
            params={'url': webhook_url},
            timeout=10
        )
        response.raise_for_status()
        result = response.json()

        if not result.get("ok"):
            raise RuntimeError(f"Webhook o`rnatilmadi: {result}")
        print("Webhook urnatildi")
    else:
        print("PUBLIC_URL mavjud emas.Webhook hozircha o`rnatilmadi.")

    yield

app = FastAPI(lifespan=lifespan)


@app.post("/webhook")
async def webhook(request: Request):

    update = await request.json()

    message = update.get("message")

    if not message:
        return {"ok": True}

    chat_id = message["chat"]["id"]
    text = message.get("text", "")

    if text == "/start":

        keyboard = language_menu()

        requests.post(
            f"{BASE_URL}/sendMessage",
            json={
                "chat_id": chat_id,
                "text": ("Assalomu alaykum! \nUzTranslate botiga xush kelibsiz!\n\n"
                         + choose_language_message(1)
                         ), "reply_markup":keyboard
            },
            timeout=10
        )

    return {"ok": True}



