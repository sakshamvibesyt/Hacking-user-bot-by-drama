import telebot
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import json
import pytz
from datetime import datetime
import time

# Load Environment Variables
load_dotenv()

# Flask App Setup
app = Flask(__name__)
CORS(app)

# Initialize Telegram Bot (Token ko environment variable se le lenge)
bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))

# Database File
DB_FILE = "users_data.json"

# --- Helper Functions ---

def load_users():
 if not os.path.exists(DB_FILE):
     return {}
     with open(DB_FILE, "r") as f:
         return json.load(f)

def save_user(user_id, user_data):
 users = load_users()
 users[user_id] = user_data
 with open(DB_FILE, "w") as f:
     json.dump(users, f, indent=4)

def send_otp_touser(user_id, otp):
 try:
     bot.send_message(user_id, f"🚀 **Login Code:** `{otp}`\n\nEnter this code on the website to login automatically.")
 except Exception as e:
     print(f"Error sending OTP: {e}")

# --- Bot Commands ---

@bot.message_handler(commands=['start'])
def send_welcome(message):
 user_id = str(message.chat.id)

 # 1. Welcome Message + Video URL
 welcome_text = "👋 **Welcome to Premium Bot!**\n\nSelect a video to start:"

 # 2. Send Video (URL based)
 # Example Video URL (Replace with your own)
 video_url = "https://www.w3schools.com/html/mov_bbb.mp4"

 bot.send_message(user_id, welcome_text)
 bot.send_video(user_id, video_url)

 # 3. Send "New Videos" Button
 markup = telebot.types.InlineKeyboardMarkup()
 btn_new = telebot.types.InlineKeyboardButton("🎬 New Videos", callback_data="new_video")
 markup.add(btn_new)
 bot.send_message(user_id, "👇 Tap below to see more:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "new_video")
def handle_new_video(call):
 user_id = str(call.message.chat.id)

 # Send a new video
 new_video_url = "https://www.w3schools.com/html/movie.mp4" # Example 2nd video
 bot.send_video(user_id, new_video_url)

 # Send "More" Button (Opens Web Page)
 markup = telebot.types.InlineKeyboard_markup()
 btn_more = telebot.types.InlineKeyboard_Button("👉 More / Login", url="https://your-website-url.com")
 markup.add(btn_more)
 bot.send_message(user/user_id, "👇 Tap below to login:", reply_markup=markup)

# --- Flask API for User Login ---

@app.route('/api/login', methods=['POST'])
def api_login():
 data = request.json
 user_id = data.get('user_id')
 code = data.get('code')

 users = load_users()

 if user_id in users:
     # User already exists, just redirect or show success
     return jsonify({"success": True, "redirect": "/dashboard.html"})
 else:
     # User not found (This means they haven't used the bot yet or code is wrong)
     return jsonify({"success": False, "message": "Invalid Code"}), 401

if __name__ == '__main__':
 print("Bot Started...")
 # Flask Server (Render ke liye 10000 port)
 app.run(host="0.0.0.0", port=10000)

 # Tum chaho toh bhi bot ko polling se run kar sakte ho:
 # bot.polling(none_stop=True)