
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is not configured!")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "Welcome to my Telegram Bot! 🤖\nI'm Senpai's first Python bot."
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "Available commands:\n/start - Start the bot\n/help - Show help"
    )

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, "You said: " + message.text)

print("Bot is running...")

bot.infinity_polling()
                     
