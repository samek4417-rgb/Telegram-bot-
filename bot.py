import telebot
from gtts import gTTS
import os

BOT_TOKEN = "YOUR_BOT_TOKEN"

bot = telebot.TeleBot(BOT_TOKEN)

# Start command
@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, 
        "🤖 Welcome!\n\nUse command:\n/sovit <text>\n\nMain use voice me convert kar dunga 🎙️")

# Sovit command (main feature)
@bot.message_handler(commands=['sovit'])
def sovit(message):
    user = message.from_user
    text = message.text.replace("/sovit", "").strip()

    if not text:
        bot.reply_to(message, "❌ Example:\n/sovit Hello bhai")
        return

    # User info (same UI feel)
    info = f"""👤 Username: {user.first_name}
🆔 User ID: {user.id}

✍️ Your Text:
{text}
"""
    bot.reply_to(message, info)

    # Text to voice
    try:
        tts = gTTS(text=text, lang='en')
        file_name = f"{user.id}.mp3"
        tts.save(file_name)

        with open(file_name, "rb") as audio:
            bot.send_voice(message.chat.id, audio)

        os.remove(file_name)

    except Exception as e:
        bot.reply_to(message, "❌ Voice error aa gaya")

# Run bot
print("Bot running...")
bot.infinity_polling()