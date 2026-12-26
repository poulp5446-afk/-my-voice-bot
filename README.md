# -my-voice-bot
.. 
import os
import subprocess
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "ابعتلي ملف MP3 وهحولهولك لتسجيل صوتي 🎧")

@bot.message_handler(content_types=['audio', 'document'])
def convert(message):
    msg = bot.reply_to(message, "جاري التحويل...")

    try:
        file_info = bot.get_file(message.audio.file_id if message.audio else message.document.file_id)
        downloaded = bot.download_file(file_info.file_path)

        with open("input.mp3", "wb") as f:
            f.write(downloaded)

        subprocess.run([
            "ffmpeg", "-y", "-i", "input.mp3",
            "-c:a", "libopus", "-b:a", "64k", "output.ogg"
        ], check=True)

        with open("output.ogg", "rb") as audio:
            bot.send_voice(message.chat.id, audio)

        bot.delete_message(message.chat.id, msg.message_id)

    except Exception as e:
        bot.reply_to(message, f"حصل خطأ: {e}")

bot.infinity_polling()
