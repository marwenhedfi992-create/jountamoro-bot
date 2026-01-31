import os
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            KeyboardButton(
                "🌐 Mini App",
                web_app=WebAppInfo(
                    url="https://example.github.io/"
                )
            )
        ]
    ]

    await update.message.reply_text(
        "ⴰⵣⵓⵍ 👋\nⴰⴷ ⵜⴱⴷⴰ ⵉ Mini App ⵏⴽ",
        reply_markup=ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )
    )

def main():
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN غير موجود")

    app = ApplicationBuilder().token(.8397214270:AAGMXSZFVK8Srhi4693HpO7UHlUk4u_tPFQ)build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
