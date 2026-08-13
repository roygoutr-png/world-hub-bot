import os
import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌍 Welcome to World Hub!\n\n"
        "এখানে আপনি অ্যাপ, FM রেডিও, খবর, আবহাওয়া, খেলাধুলা, AI "
        "এবং আরও অনেক তথ্য ও সেবা পাবেন।\n\n"
        "📱 /apps\n"
        "📻 /radio\n"
        "📰 /news\n"
        "🌤️ /weather\n"
        "🏏 /sports\n"
        "🤖 /ai\n"
        "🔍 /search"
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not set")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
