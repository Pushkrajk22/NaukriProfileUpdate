import requests
import json

from dotenv import load_dotenv 
import os 
import datetime

load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
CHAT_IDV = os.getenv("CHAT_IDV")


def send_telegram_message(message: str = "Message from Naukri Resume Uploader"):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    text = f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} :\n{message}"

    chat_ids = [CHAT_ID, CHAT_IDV]

    for chat_id in chat_ids:
        data = {
            "chat_id": chat_id,
            "text": text
        }

        response = requests.post(url, data=data)
        print(response.json())



