import os
import telebot
from flask import Flask, request, abort

TOKEN = os.environ.get("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🐔 أهلاً بك في Chicken Dash Bot!\n"
        "سأرسل لك تنبيهات تجريبية عن اللعبة.\n"
        "لا أستطيع التنبؤ بالنتائج أو ضمان الربح."
    )

@app.route("/")
def home():
    return "Chicken Dash Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    if not request.is_json:
        abort(403)

    update = telebot.types.Update.de_json(request.get_json())
    bot.process_new_updates([update])
    return "OK", 200

webhook_url = os.environ.get("RENDER_EXTERNAL_URL")

if webhook_url:
    bot.remove_webhook()
    bot.set_webhook(url=webhook_url + "/webhook")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
