"""Entry point for the Luci Telegram bot."""

from __future__ import annotations

import logging

from telethon import TelegramClient, events

from modules import payment, uploader
from utils.config import API_HASH, API_ID, BOT_TOKEN

logging.basicConfig(level=logging.INFO)

bot = TelegramClient("luci", API_ID, API_HASH).start(bot_token=BOT_TOKEN)


@bot.on(events.NewMessage)
async def handle_new_message(event):
    await uploader.handle_upload(event)


@bot.on(events.CallbackQuery)
async def handle_callback(event):
    await payment.handle_callback(event)


if __name__ == "__main__":
    bot.run_until_disconnected()
