import os
from contextlib import asynccontextmanager

import requests
from fastapi import FastAPI , Request
from dotenv import load_dotenv

from services import *
from globals import *
from database import *
from translate_words import translate_text

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH, override=True)

BOT_TOKEN = os.getenv("BOT_TOKEN")
PUBLIC_URL = os.getenv("PUBLIC_URL")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN .env faylida topilmadi!")

BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"

user_states = {}

def send_message(chat_id,message_text,keyboard=None):
    payload = {
        'chat_id': chat_id,
        'text': str(message_text)
    }

    if keyboard:
        payload['reply_markup'] = keyboard

    response = requests.post(
        f"{BASE_URL}/sendMessage",
        json=payload,
        timeout=10
    )

    response.raise_for_status()

    result = response.json()

    if not result.get('ok'):
        raise RuntimeError(f"Telegram xatosi: {result}")
    return result

def get_interface_language(text):
    languages = {
        BTN_LANG_UZ: 1,
        BTN_LANG_RU: 2,
        BTN_LANG_EN: 3
    }
    return languages.get(text)

def get_target_language(text, interface_language):

    targets = {
        BTN_TRANSLATE_UZ[interface_language]: "uz",
        BTN_TRANSLATE_RU[interface_language]: "ru",
        BTN_TRANSLATE_EN[interface_language]: "en"
    }

    return targets.get(text)

def show_main_menu(chat_id,interface_language):
    user_states[chat_id] = {
        "step":"main_menu",
        "interface_language": interface_language,
    }
    send_message(
        chat_id,
        welcome_message,
        main_menu(interface_language)
    )

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()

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

@app.get('/')
async def home():
    return {"status":"UzTranslate bot running"}

@app.post("/webhook")
async def webhook(request: Request):

    update = await request.json()

    message = update.get("message")

    if not message:
        return {"ok": True}

    chat_id = message["chat"]["id"]
    text = message.get("text", "")

    telegram_user = message.get("from",{})
    username = telegram_user.get("username")

    if text == "/start":

        user = get_user(chat_id)
        if user:
            interface_language = int(user["interface_language"])
            show_main_menu(chat_id,interface_language)
        else:
            user_states[chat_id] = {
                "step":"choose_language"
            }
            send_message(
                chat_id,
                welcome_message(1)
                + "\n\n"
                + choose_language_message(1),
                language_menu()
            )
        return {"ok": True}
    state = user_states.get(chat_id)

    if not state:
        user = get_user(chat_id)
        if user:
            interface_language = int(user["interface_language"])
            show_main_menu(chat_id,interface_language)
        else:
            user_states[chat_id] = {
                "step":"choose_language"
            }
            send_message(
                chat_id,
                welcome_message(1)
                + "\n\n"
                + choose_language_message(1),
                language_menu()
            )
        return {"ok": True}
    step =state["step"]

    if step in ("choose_language","change_language"):

        interface_language = get_interface_language(text)

        if interface_language is None:
            current_language = state.get("interface_langauge",1)

            send_message(
                chat_id,
                language_warning(current_language),
                language_menu()
            )
            return {"ok":True}

        if step == "change_language":
            update_interface_language(
                chat_id,
                interface_language
            )
            show_main_menu(chat_id,interface_language)
            return {"ok":True}
        user_states[chat_id] = {
            "step":"first_name",
            "interface_langauge":interface_language
        }
        send_message(
            chat_id,
            first_name(interface_language)
        )
        return {"ok":True}

    if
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



