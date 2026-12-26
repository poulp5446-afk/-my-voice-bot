import os
import subprocess
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['audio', 'document'])
def convert_audio(message):
    file_info = bot.get_file(message.document.file_id if message.document else message.audio.file_id)

    downloaded = bot.download_file(file_info.file_path)

    with open("input.mp3", "wb") as f:
        f.write(downloaded)

    subprocess.run([
        "ffmpeg", "-y", "-i", "input.mp3",
        "-c:a", "libopus", "-b:a", "64k",
        "output.ogg"
    ])

    with open("output.ogg", "rb") as audio:
        bot.send_voice(message.chat.id, audio)

    os.remove("input.mp3")
    os.remove("output.ogg")

bot.infinity_polling()
