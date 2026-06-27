import asyncio
import threading
from flask import Flask

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
)

from config import BOT_TOKEN
from handlers.start import start
from handlers.support import private_message
from handlers.announcement import admin_handler

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(
        filters.ChatType.PRIVATE,
        private_message
    )
)

app.add_handler(
    MessageHandler(
        filters.ALL,
        admin_handler
    )
)

def run_bot():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    app.run_polling(stop_signals=None)

threading.Thread(target=run_bot).start()

flask_app = Flask(__name__)

@flask_app.route("/")
def home():
    return "Sandy Support Bot is running!"

if __name__ == "__main__":
    flask_app.run(
        host="0.0.0.0",
        port=10000
    )