from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
)
from telegram.ext import CallbackQueryHandler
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

print("Bot Started Successfully")

app.run_polling()