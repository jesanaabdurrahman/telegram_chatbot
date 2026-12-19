
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv
from groq import Groq
import sys


# Load environment variables
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
telegram_api_key = os.getenv("telegram_api_key")


class Reference:
    '''
    A class to store previous responses from the Groq API.
    '''
    def __init__(self):
        self.reference = []


reference = Reference()


# Clear function
def clear():
    reference.reference = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ]


# Groq model name
model_name = "openai/gpt-oss-20b"

# Initialize Groq client
client = Groq(api_key=groq_api_key)

# Initialize bot and dispatcher
bot = Bot(token=telegram_api_key)
dp = Dispatcher()


# Start command handler
@dp.message(Command("start"))
async def command_start_handler(message: types.Message):

    await message.reply(
        "Hi!\nI am Echo bot!\nPowered by Jasana."
    )


# Help command handler
@dp.message(Command("help"))
async def help_command_handler(message: types.Message):

    await message.reply(
        "Hello! I am your AI chatbot.\n\n"
        "You can ask me questions about:\n"
        "- Python programming\n"
        "- Artificial Intelligence\n"
        "- General knowledge\n\n"
        "Just type your question and I will answer using Groq AI!"
    )


# Clear command
@dp.message(Command("clear"))
async def clear_command(message: types.Message):
    clear()
    await message.reply("Previous conversation cleared!")


# Question Answering using Chat Completion
@dp.message()
async def question_answer(message: types.Message):

    # Add system message only at the beginning
    if len(reference.reference) == 0:
        reference.reference.append({
            "role": "system",
            "content": "You are a helpful AI assistant."
        })

    # Store previous and current user messages
    reference.reference.append({
        "role": "user",
        "content": message.text
    })

    response = await asyncio.to_thread(
        client.chat.completions.create,
        model=model_name,
        messages=reference.reference
    )

    answer = response.choices[0].message.content

    # Store Groq's previous response
    reference.reference.append({
        "role": "assistant",
        "content": answer
    })

    await message.reply(answer)


# Main function
async def main():
    await dp.start_polling(bot)


# Run the bot
if __name__ == "__main__":
    asyncio.run(main())
