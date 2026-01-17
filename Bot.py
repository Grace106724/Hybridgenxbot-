import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Read token from environment variable
TOKEN = os.getenv("TELEGRAM_API_KEY")
if not TOKEN:
    raise ValueError("TELEGRAM_API_KEY is not set. Please set it in environment variables.")

# Replace with your Telegram user ID
YOUR_CHAT_ID = "123456789"  # <-- put your numeric Telegram ID here

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Hello! HybridGenXBot is now online and ready to assist you!"
    )

# Function to notify you when bot starts
async def notify_startup(app):
    await app.bot.send_message(
        chat_id=YOUR_CHAT_ID,import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Read token from environment variable
TOKEN = os.getenv("TELEGRAM_API_KEY")
if not TOKEN:
    raise ValueError("TELEGRAM_API_KEY is not set. Please set it in environment variables.")

# Replace with your Telegram user ID
YOUR_CHAT_ID = "123456789"  # <-- put your numeric Telegram ID here

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Hello! HybridGenXBot is now online and ready to assist you!"
    )

# Function to notify you when bot starts
async def notify_startup(app):
    await app.bot.send_message(
        chat_id=YOUR_CHAT_ID,8328780528
        text="✅ HybridGenXBot is live and running!"
    )

# Build bot application
app = ApplicationBuilder().token(TOKEN).build()

# Add /start handler
app.add_handler(CommandHandler("start", start))

print("HybridGenXBot is starting...")

# Schedule startup notification (runs 1 second after start)
app.job_queue.run_once(notify_startup, when=1)

# Start polling (keeps the bot live)
app.run_polling()

        text="✅ HybridGenXBot is live and running!"
    )

# Build bot application
app = ApplicationBuilder().token(TOKEN).build()

# Add /start handler
app.add_handler(CommandHandler("start", start))

print("HybridGenXBot is starting...")

# Schedule startup notification (runs 1 second after start)
app.job_queue.run_once(notify_startup, when=1)

# Start polling (keeps the bot live)
app.run_polling()
