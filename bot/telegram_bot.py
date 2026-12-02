import os
from contextlib import asynccontextmanager
import requests
from fastapi import FastAPI , Request
from dotenv import load_dotenv

load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
BASE_URL = "https://api.telegram.org/bot{TELEGRAM_TOKEN}"

@asynccontextmanager
async def lifespan(app: FastAPI):
    webhook_url = os.getenv("PUBLIC_URL") + "/webhook"
    requests.get(f"{BASE_URL}/setWebhook?url={webhook_url}")
    yield

app = FastAPI(lifespan=lifespan)

