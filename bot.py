# bot.py
import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

def get_token() -> str:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if token:
        return token
    try:
        from config import TOKEN  # کنار فایل، config.py با متغیر TOKEN
        return TOKEN
    except Exception:
        pass
    raise RuntimeError("توکن پیدا نشد! یا TELEGRAM_BOT_TOKEN رو ست کن یا config.py بساز.")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("سلام! 👋 من آنلاینم.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(f"گفتی: {update.message.text}")

def main() -> None:
    token = get_token()
    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # نکته: این تابع بلاک‌کننده است و خودش لوپ asyncio را کنترل می‌کند.
    app.run_polling(
        poll_interval=0.0,
        timeout=10,
        drop_pending_updates=True,
        allowed_updates=None,
    )

if __name__ == "__main__":
    main()
