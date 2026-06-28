from src.core.config import ConfigLoader
from src.notifier import TelegramNotifier

config = ConfigLoader().load()

notifier = TelegramNotifier(config)

notifier.send(
    "🚀 Jarvis Cloud Hunter\n\nTelegram integration successful."
)

print("Message Sent.")