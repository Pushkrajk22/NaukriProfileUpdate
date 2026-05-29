import requests
import json

from dotenv import load_dotenv 
import os 
import datetime

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")


def send_telegram_message(message: str ="Message from Naukri Resume Uploader"):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} :\n{message}"
    }
    requests.post(url, data=data)

