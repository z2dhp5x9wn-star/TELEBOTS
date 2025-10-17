from telethon import TelegramClient, events
from modules import uploader, payment
from utils.config import BOT_TOKEN, API_ID, API_HASH

bot = TelegramClient('luci', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

@bot.on(events.NewMessage)
async def handle_new_message(event):
    await uploader.handle_upload(event)

@bot.on(events.CallbackQuery)
async def handle_callback(event):
    await payment.handle_callback(event)

bot.run_until_disconnected()
