
import os
import logging
import telebot
from flask import Flask, request, abort

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)
bot.set_update_listener(lambda updates: logger.info("Listener received %s update(s)", len(updates)))

app = Flask(__name__)

@bot.message_handler(commands=["start"])
def start(message):
    logger.info("START received from chat %s", message.chat.id)
    try:
        bot.send_message(
            message.chat.id,
            "🐔 أهلاً بك في Chicken Dash Bot!\n"
            "البوت يعمل الآن بنجاح!\n"
            "سأرسل لك تنبيهات تجريبية عن اللعبة.\n"
            "لا أستطيع التنبؤ بالنتائج أو ضمان الربح."
        )
        logger.info("START reply sent successfully")
    except Exception:
        logger.exception("Failed to send START reply")

@bot.message_handler(func=lambda message: True)
def other_messages(message):
    logger.info("Message received")
    try:
        bot.reply_to(message, "🐔 البوت يستقبل رسائلك بنجاح!")
    except Exception:
        logger.exception("Failed to send message reply")

@app.route("/")
def home():
    return "Chicken Dash Bot is running!", 200

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True)
    logger.info(
        "Incoming update keys: %s",
        list(data.keys()) if data else "NO DATA"
    )

    if not data:
        abort(400)

    try:
        update = telebot.types.Update.de_json(data)
        bot.process_new_updates([update])
        logger.info("Update processed successfully")
        return "OK", 200
    except Exception:
        logger.exception("Webhook processing failed")
        return "Error", 500

webhook_url = os.environ.get("RENDER_EXTERNAL_URL")

if webhook_url:
    result = bot.set_webhook(
        url=webhook_url.rstrip("/") + "/webhook"
    )
    logger.info("Webhook registration result: %s", result)
else:
    logger.error("RENDER_EXTERNAL_URL is missing")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
