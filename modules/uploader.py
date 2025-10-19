"""Handle inbound uploads and enrich them before posting."""

from __future__ import annotations

import asyncio
import logging
import random
from typing import Sequence

from telethon import Button

from utils import cache

from . import ai_cta, enhancer

logger = logging.getLogger(__name__)
_CACHE_TTL_SECONDS = 60 * 60  # Avoid reposting the same clip for one hour.
_BUTTON_TEXTS: Sequence[str] = (
    "🎟 Join Now — UGX 3 500",
    "🔥 Unlock Premium Access",
    "💎 Go HD — Join for UGX 3 500",
    "🚀 Get Full Movies Now",
    "🎬 Become Premium Member",
)


def _pick_button_label() -> str:
    return random.choice(_BUTTON_TEXTS)


async def handle_upload(event) -> None:
    sender = await event.get_sender()
    if sender.bot or not event.video:
        return

    title = event.file.name or event.raw_text or "Untitled Clip"
    if cache.get(title):
        logger.debug("Skipping duplicate upload for title: %s", title)
        return

    logger.info("Processing new upload: %s", title)
    path = await event.download_media()
    enhanced_path = enhancer.enhance_video(path, watermark_text="Luci Premium")
    cta = ai_cta.get_cta(title)

    caption_top = f"🎬 {title}"
    caption_bottom = f"\n\n{cta}" if cta else ""
    button_label = _pick_button_label()

    await event.client.send_message(event.chat_id, caption_top)
    await asyncio.sleep(1)
    await event.client.send_file(
        event.chat_id,
        enhanced_path,
        caption=caption_bottom,
        buttons=Button.inline(button_label, data=b"pay"),
    )
    cache.set(title, True, ttl=_CACHE_TTL_SECONDS)
