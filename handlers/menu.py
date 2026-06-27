from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import ContextTypes
from config import CONTACT_BOT, PAYMENT_LINK

async def show_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎯 Favorite Batches", callback_data="batches")],
        [InlineKeyboardButton("💰 Buy", callback_data="buy")],
        [InlineKeyboardButton("📞 Contact", callback_data="contact")],
        [InlineKeyboardButton("ℹ️ About", callback_data="about")],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    text = (
        "🚀 *Welcome to APEX Study*\n\n"
        "Choose an option below."
    )

    if update.message:
        await update.message.reply_text(
            text,
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )
    else:
        await update.callback_query.edit_message_text(
            text,
            reply_markup=reply_markup,
            parse_mode="Markdown"
        )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data

    # FAVORITE BATCHES
    if data == "batches":
        keyboard = [
            [InlineKeyboardButton("📘 Sigma 12 - ₹1099", callback_data="sigma")],
            [InlineKeyboardButton("💻 Alpha DSA C++ - ₹499", callback_data="dsa")],
            [InlineKeyboardButton("🎓 NIMCET + MCA CET - ₹999", callback_data="nimcet")],
            [InlineKeyboardButton("🔙 Back", callback_data="menu")]
        ]

        await query.edit_message_text(
            "🎯 *Favorite Batches*",
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    elif data == "sigma":
        text = (
            "📘 *Sigma 12*\n\n"
            "💰 Price: ₹1099\n\n"
            "Complete preparation batch.\n"
            "Recorded lectures + notes + support."
        )

        keyboard = [
            [InlineKeyboardButton("💰 Buy Now", callback_data="buy")],
            [InlineKeyboardButton("🔙 Back", callback_data="batches")]
        ]

        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    elif data == "dsa":
        text = (
            "💻 *Alpha DSA C++*\n\n"
            "💰 Price: ₹499\n\n"
            "Complete DSA course with practice questions."
        )

        keyboard = [
            [InlineKeyboardButton("💰 Buy Now", callback_data="buy")],
            [InlineKeyboardButton("🔙 Back", callback_data="batches")]
        ]

        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    elif data == "nimcet":
        text = (
            "🎓 *NIMCET + MCA CET*\n\n"
            "💰 Price: ₹999\n\n"
            "Complete preparation batch for MCA entrances."
        )

        keyboard = [
            [InlineKeyboardButton("💰 Buy Now", callback_data="buy")],
            [InlineKeyboardButton("🔙 Back", callback_data="batches")]
        ]

        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # BUY
    elif data == "buy":
        text = (
            "💳 *Payment Steps*\n\n"
            "1️⃣ Click the button below.\n"
            "2️⃣ Enter your amount and complete payment.\n"
            "3️⃣ After payment, send the screenshot in this chat.\n"
            "4️⃣ Our team will verify and provide access."
        )

        keyboard = [
            [InlineKeyboardButton(
                "🛒 Buy Amazon Pay Gift Card",
                url=PAYMENT_LINK
            )],
            [InlineKeyboardButton("🔙 Back", callback_data="menu")]
        ]

        await query.edit_message_text(
            text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode="Markdown"
        )

    # CONTACT
    elif data == "contact":
        keyboard = [
            [InlineKeyboardButton(
                "📞 Contact Support",
                url=CONTACT_BOT
            )],
            [InlineKeyboardButton("🔙 Back", callback_data="menu")]
        ]

        await query.edit_message_text(
            "📞 Contact our support team.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    # ABOUT
    elif data == "about":
        keyboard = [
            [InlineKeyboardButton("🔙 Back", callback_data="menu")]
        ]

        await query.edit_message_text(
            "ℹ️ APEX Study provides affordable and trusted batches.\n\n"
            "No hidden charges and no scams.\n"
            "Our goal is to provide quality content and support.",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

    elif data == "menu":
        await show_menu(update, context)