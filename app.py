import os
import threading
import logging
from flask import Flask, jsonify, send_from_directory
from dotenv import load_dotenv
import telebot
from telebot import types

load_dotenv()
logging.basicConfig(level=logging.INFO)
log = logging.getLogger("hacking-web")

app = Flask(__name__, static_folder=".")
BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
WEBSITE_URL = os.getenv("WEBSITE_URL", "").strip()
BOT_USERNAME = os.getenv("BOT_USERNAME", "").strip().lstrip("@")

bot = telebot.TeleBot(BOT_TOKEN) if BOT_TOKEN else None
_polling_started = False

VIDEOS = [
    ("Welcome video", "https://www.w3schools.com/html/mov_bbb.mp4"),
    ("More videos", "https://www.w3schools.com/html/movie.mp4"),
]

def video_keyboard():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("🎬 More videos", callback_data="more_videos"))
    if WEBSITE_URL.startswith(("https://", "http://")):
        markup.add(types.InlineKeyboardButton("🌐 Open website", url=WEBSITE_URL))
    return markup

if bot:
    @bot.message_handler(commands=["start"])
    def start(message):
        bot.send_message(
            message.chat.id,
            "👋 Welcome!\n\nChoose a video below. This bot never asks for Telegram login codes or passwords.",
            reply_markup=video_keyboard()
        )
        bot.send_video(message.chat.id, VIDEOS[0][1], caption=VIDEOS[0][0])

    @bot.callback_query_handler(func=lambda call: call.data == "more_videos")
    def more_videos(call):
        try:
            bot.answer_callback_query(call.id)
            bot.send_video(
                call.message.chat.id,
                VIDEOS[1][1],
                caption=VIDEOS[1][0],
                reply_markup=video_keyboard()
            )
        except Exception:
            log.exception("Could not send video")

def start_bot_polling():
    global _polling_started
    if not bot or _polling_started:
        return
    _polling_started = True

    def run():
        try:
            bot.infinity_polling(skip_pending=True, timeout=30, long_polling_timeout=30)
        except Exception:
            log.exception("Telegram polling stopped")

    threading.Thread(target=run, daemon=True).start()

@app.get("/")
def home():
    return send_from_directory(".", "index.html")

@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "bot_token_configured": bool(BOT_TOKEN),
        "bot_polling_enabled": bool(bot)
    })

if bot:
    start_bot_polling()
else:
    log.warning("BOT_TOKEN is missing; website will run, but Telegram bot polling is disabled.")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "10000")))
