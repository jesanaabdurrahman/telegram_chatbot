import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN") or os.getenv("telegram_api_key")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SYSTEM_PROMPT = "You are a helpful AI assistant. Answer clearly and concisely."

dp = Dispatcher()
client: Groq | None = None


def get_ai_reply(user_text: str) -> str:
    if client is None:
        raise RuntimeError("Groq client is not initialized.")
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        temperature=0.7,
        max_tokens=1024,
    )
    return (response.choices[0].message.content or "").strip() or "Sorry, I couldn't generate a response."


@dp.message(Command("start"))
async def command_start_handler(message: types.Message) -> None:
    await message.reply(
        "Hi! I'm an AI Telegram bot powered by Groq.\n"
        "Send me a message and I'll reply.\n\n"
        "Commands:\n"
        "/help - show help\n"
    )


@dp.message(Command("help"))
async def help_command_handler(message: types.Message) -> None:
    await message.reply(
        "Ask me anything and I'll answer using a Groq-hosted LLM.\n\n"
        "Commands:\n"
        "/start - welcome message\n"
        "/help - this message\n\n"
        "Note: I don't store conversation history; each message is answered on its own."
    )


@dp.message()
async def handle_message(message: types.Message) -> None:
    user_text = (message.text or "").strip()
    if not user_text:
        await message.reply("Please send a text message.")
        return

    try:
        answer = await asyncio.to_thread(get_ai_reply, user_text)
        await message.reply(answer)
    except Exception:
        logger.exception("Failed to generate reply")
        await message.reply("Something went wrong while generating a reply. Please try again.")


async def main() -> None:
    if not TELEGRAM_BOT_TOKEN:
        raise RuntimeError("Missing TELEGRAM_BOT_TOKEN (or telegram_api_key) in environment.")
    if not GROQ_API_KEY:
        raise RuntimeError("Missing GROQ_API_KEY in environment.")

    global client
    client = Groq(api_key=GROQ_API_KEY)
    bot = Bot(token=TELEGRAM_BOT_TOKEN)

    logger.info("Starting bot with model %s", GROQ_MODEL)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
