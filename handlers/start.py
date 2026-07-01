from telegram import Update
from telegram.ext import ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"👋 Welcome to APEX Study..!\n\n"
"If you have any questions regarding batches, fees, please type your message below Or Please join the group. Sometimes the bot doesn't reply..\n\n"
"Please Join This Group For Updates: \n 🔗 https://t.me/+7UU-Yb_K7E03YjJl"
)
