from telegram import Update
from telegram.ext import ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"👋 Welcome to APEX Study..!\n\n"
"If you have any questions regarding batches, fees, please type your message below.\n\n"
"📩 Send your message and our support team will get back to you shortly."
)
