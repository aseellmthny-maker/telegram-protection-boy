from pyrogram import Client, filters

API_ID = "ضع هنا api_id"
API_HASH = "ضع هنا api_hash"
BOT_TOKEN = "ضع هنا توكن البوت"

# قائمة البوتات المصرح لها فقط (أضف أسماء البوتات الموثوقة هنا)
ALLOWED_BOTS = ["YourAllowedBotUsername"]

app = Client("bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# حماية من الروابط
@app.on_message(filters.group & filters.text)
def anti_links(client, message):
    if "http://" in message.text or "https://" in message.text or "t.me/" in message.text:
        message.delete()
        message.reply_text("🚫 يمنع إرسال الروابط في هذه المجموعة!", quote=True)

# طرد بوتات غير مصرح بها
@app.on_chat_member_updated(filters.group)
def kick_unwanted_bots(client, chat_member_updated):
    new_member = chat_member_updated.new_chat_member
    if new_member.user.is_bot and new_member.user.username not in ALLOWED_BOTS:
        client.kick_chat_member(chat_member_updated.chat.id, new_member.user.id)
        client.send_message(chat_member_updated.chat.id, f"🚫 تم طرد بوت غير مصرح به: @{new_member.user.username}")

app.run()