from telegram import Update
from telegram.ext import ContextTypes
from config import ADMIN_GROUP_ID, STUDENT_GROUP_ID

async def admin_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != ADMIN_GROUP_ID:
        return

    # Reply to student
    if update.message.reply_to_message:
        replied_id = update.message.reply_to_message.message_id

        if replied_id in context.bot_data:
            user_id = context.bot_data[replied_id]

            if update.message.text:
                await context.bot.send_message(
                    chat_id=user_id,
                    text=f"📩 APEX Study Support\n\n{update.message.text}"
                )

            elif update.message.photo:
                await context.bot.send_photo(
                    chat_id=user_id,
                    photo=update.message.photo[-1].file_id,
                    caption=update.message.caption or ""
                )

            elif update.message.document:
                await context.bot.send_document(
                    chat_id=user_id,
                    document=update.message.document.file_id,
                    caption=update.message.caption or ""
                )

            return

    # Announcement to students group
    if update.message.text:
        await context.bot.send_message(
            chat_id=STUDENT_GROUP_ID,
            text=update.message.text
        )

    elif update.message.photo:
        await context.bot.send_photo(
            chat_id=STUDENT_GROUP_ID,
            photo=update.message.photo[-1].file_id,
            caption=update.message.caption or ""
        )

    elif update.message.document:
        await context.bot.send_document(
            chat_id=STUDENT_GROUP_ID,
            document=update.message.document.file_id,
            caption=update.message.caption or ""
        )