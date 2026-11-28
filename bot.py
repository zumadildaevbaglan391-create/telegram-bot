import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")  # Render-да қоясың
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Сәлем! Бот жұмыс істеп тұр ✅")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.send_message(message.chat.id, f"Сен жаздың: {message.text}")

bot.infinity_polling()
