import os
import asyncio
from telegram import Bot
from subjects import subjects
from question_generator import generate_question

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@Class_11Important"

async def create_post():
    bot = Bot(token=TOKEN)

    message = "📚 *Class 11 Important Questions Bank*\n\n"

    for stream in subjects:
        for subject, lang in subjects[stream].items():
            question = generate_question(subject, lang)

            message += f"📖 Subject: {subject}\n"
            message += f"❓ {question}\n"
            message += f"🔥 Important\n\n"

    await bot.send_message(chat_id=CHANNEL, text=message, parse_mode="Markdown")

if __name__ == "__main__":
    asyncio.run(create_post())
