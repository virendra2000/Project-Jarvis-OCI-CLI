"""
Telegram Notification Module
"""

import requests

import os

from dotenv import load_dotenv

load_dotenv()
class TelegramNotifier:

    def __init__(self, config):

        telegram = config["notifications"]["telegram"]

        self.enabled = telegram["enabled"]
        self.bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = os.getenv("TELEGRAM_CHAT_ID")

    def send(self, message: str):

        if not self.enabled:
            return

        url = f"https://api.telegram.org/bot{self.bot_token}/sendMessage"

        payload = {
            "chat_id": self.chat_id,
            "text": message,
        }

        try:

            response = requests.post(
                url,
                json=payload,
                timeout=10,
            )

            response.raise_for_status()

        except Exception as e:

            print(f"Telegram Error: {e}")