import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🐔 أهلاً بك في Chicken Dash Bot!\n"
        "سأرسل لك تنبيهات تجريبية عن اللعبة.\n"
        "تنبيه: لا أستطيع التنبؤ بالنتائج أو ضمان الربح."
    )

bot.infinity_polling()
