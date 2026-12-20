# Telegram AI Chatbot (aiogram + Groq)

A simple Telegram chatbot built with [aiogram 3](https://docs.aiogram.dev/) that answers user messages using a Groq-hosted LLM.

## Features
- `/start` and `/help` commands
- AI-powered replies to text messages via Groq Chat Completions
- Environment-based configuration (no secrets in code)
- Basic error handling and logging
- Runs the Groq call off the event loop to keep the bot responsive

## Tech Stack
- Python
- aiogram 3
- Groq Python SDK
- python-dotenv

## Project Structure
```text
.
├── main.py           # Bot entry point
├── requirements.txt  # Python dependencies
├── .env.example      # Example environment variables
└── .gitignore
```

## Prerequisites
- Python 3.10+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- A Groq API key from [Groq Console](https://console.groq.com/)

## Setup
1. Clone the repository and enter the project folder.
2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file from the example and fill in your keys:
   ```bash
   # Windows (PowerShell)
   Copy-Item .env.example .env
   # macOS/Linux
   cp .env.example .env
   ```
   Then edit `.env`:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
   GROQ_MODEL=llama-3.1-8b-instant
   ```

## Run
```bash
python main.py
```
Open your bot in Telegram and send a message.

## Configuration
| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Your Groq API key |
| `TELEGRAM_BOT_TOKEN` | Yes | Telegram bot token from BotFather |
| `GROQ_MODEL` | No | Groq model name (default: `llama-3.1-8b-instant`) |

> The app also accepts `telegram_api_key` for backward compatibility, but `TELEGRAM_BOT_TOKEN` is preferred.

## Notes / Limitations
- This version does **not** keep per-user conversation history (each message is answered independently). This avoids unbounded memory growth and cross-user context leaks.
- The bot responds to text messages; non-text messages prompt the user to send text.

## Possible Improvements
- Add per-user conversation memory with a size limit / TTL
- Add streaming responses
- Support group chats and command menus
- Add Dockerfile and deployment instructions
- Add tests and CI

## License
MIT (or update to your preferred license)
