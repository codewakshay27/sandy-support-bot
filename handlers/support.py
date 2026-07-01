import json
import os
import time
from telegram import Update
from telegram.ext import ContextTypes
from config import ADMIN_GROUP_ID

async def private_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    file_path = "data/users.json"

    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            try:
                users = json.load(f)
            except:
                users = {}
    else:
        users = {}

    user = update.effective_user

    username = (
        f"@{user.username}"
        if user.username
        else "No Username"
    )

    caption = (
        f"📩 New Support Message\n\n"
        f"👤 Name: {user.full_name}\n"
        f"🔗 Username: {username}\n"
        f"🆔 ID: {user.id}"
    )

    # TEXT
    if update.message.text:
        sent = await context.bot.send_message(
            chat_id=ADMIN_GROUP_ID,
            text=f"{caption}\n\n💬 Message:\n{update.message.text}"
        )

    # PHOTO / SCREENSHOT
    elif update.message.photo:
        sent = await context.bot.send_photo(
            chat_id=ADMIN_GROUP_ID,
            photo=update.message.photo[-1].file_id,
            caption=caption
        )

    # PDF / DOCUMENT
    elif update.message.document:
        sent = await context.bot.send_document(
            chat_id=ADMIN_GROUP_ID,
            document=update.message.document.file_id,
            caption=caption
        )

    else:
        return

    # Reply system ke liye mapping save
    context.bot_data[sent.message_id] = user.id

    # ==========================
    # 24 HOURS CONFIRMATION
    # ==========================
    user_id = str(user.id)
    current_time = int(time.time())

    send_confirmation = False

    if user_id not in users:
        send_confirmation = True
    else:
        last_time = users[user_id]
        if current_time - last_time >= 86400:
            send_confirmation = True

    if send_confirmation:
        users[user_id] = current_time

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=4)

        await update.message.reply_text(
            "✅ Aapka message APEX Study Support team ko bhej diya gaya hai.\nHum jald reply karenge.OR \nPlease join the group. Sometimes the bot doesn't reply.\n 🔗 https://t.me/+7UU-Yb_K7E03YjJl"
        )