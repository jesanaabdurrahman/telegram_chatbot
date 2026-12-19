import logging
from aiogram import Bot,Dispatcher,types
from dotenv import load_dotenv
import os
import asyncio
from aiogram.filters import Command
import sys
from groq import Groq

load_dotenv()
telegram_api_key = os.getenv("telegram_api_key")
#print(telegram_api_key)

#configure logging


import asyncio
import logging

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

logging.basicConfig(level=logging.INFO)

# Initialize bot and dispatcher
bot = Bot(token=telegram_api_key)
dp = Dispatcher()


# Start and help command handler
@dp.message(Command(commands=["start", "help"]))
async def command_start_handler(message: types.Message):
    """
    This handler receives /start and /help commands.
    """

    await message.reply(
        "Hi!\nI am Echo bot!\nPowered by jasana."
    )


# Echo message handler
@dp.message()
async def echo(message: types.Message):
    await message.answer(message.text or "")


# Main function
async def main():
    await dp.start_polling(bot)


# Run the bot
if __name__ == "__main__":
    asyncio.run(main())
