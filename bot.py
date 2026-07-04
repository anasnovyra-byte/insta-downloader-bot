import os
import telebot
from yt_dlp import YoutubeDL

# ---- CONFIGURATION ----
# Token aur Chat ID set kar di gayi hai
BOT_TOKEN = "8953082034:AAFNRBXSR_WTX-dPdPZCcAnJuU8Ot0DdPq4" 
ALLOWED_CHAT_ID = 7999305312 
# -----------------------

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    if message.chat.id != ALLOWED_CHAT_ID:
        bot.reply_to(message, "❌ Access Denied!")
        return
    bot.reply_to(message, "👋 Welcome! Mujhe koi bhi Instagram Reel ya Video ka link bhejein, main use download karke send kar doonga.")

@bot.message_handler(func=lambda message: True)
def handle_instagram_link(message):
    if message.chat.id != ALLOWED_CHAT_ID:
        return

    url = message.text.strip()
    
    if "instagram.com" not in url:
        bot.reply_to(message, "⚠️ Kripya sirf ek sahi Instagram link bhejein.")
        return

    status_msg = bot.reply_to(message, "⏳ Video fetch kiye ja rahi hai... Kripya intezar karein.")
    
    video_filename = f"video_{message.chat.id}.mp4"
    ydl_opts = {
        'outtmpl': video_filename,
        'format': 'best',
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        if os.path.exists(video_filename):
            bot.edit_message_text("🚀 Video download ho gayi hai! Ab Telegram par upload ho rahi hai...", message.chat.id, status_msg.message_id)
            
            with open(video_filename, 'rb') as video_file:
                bot.send_video(message.chat.id, video_file, caption="✨ Aapki Instagram Video Ready Hai!")
            
            os.remove(video_filename)
            bot.delete_message(message.chat.id, status_msg.message_id)
        else:
            bot.edit_message_text("❌ Video file nahi mil saki.", message.chat.id, status_msg.message_id)

    except Exception as e:
        bot.edit_message_text(f"❌ Error: Video download nahi ho saki.", message.chat.id, status_msg.message_id)
        if os.path.exists(video_filename):
            os.remove(video_filename)

if __name__ == "__main__":
    print("Instagram Downloader Bot active ho gaya hai...")
    bot.infinity_polling()
