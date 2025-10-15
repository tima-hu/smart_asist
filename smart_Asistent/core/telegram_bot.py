import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
import subprocess

# Вставь сюда свой токен Telegram-бота
TELEGRAM_TOKEN = '7597783145:AAHfq3Df6bKUCoObIPLp42ojCDYtvxFnWtc'

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Привет! Я твой умный ассистент. Используй команды /help для списка.')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "/start - начать\n"
        "/help - помощь\n"
        "/run <команда> - запустить программу\n"
        "/notes - показать заметки\n"
        "/addnote <текст> - добавить заметку\n"
    )
    await update.message.reply_text(help_text)

async def run_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        cmd = ' '.join(context.args)
        try:
            subprocess.Popen(cmd, shell=True)
            await update.message.reply_text(f"Запущена команда: {cmd}")
        except Exception as e:
            await update.message.reply_text(f"Ошибка запуска: {e}")
    else:
        await update.message.reply_text("Пожалуйста, укажи команду после /run")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Вы написали: {update.message.text}")

def run_bot():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("run", run_command))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Бот запущен...")
    app.run_polling()

