from utils import cache
from modules import enhancer, ai_cta
import asyncio, random

async def handle_upload(event):
    sender = await event.get_sender()
    if not sender.bot and event.video:
        title = event.file.name or event.raw_text or "Untitled Clip"
        if cache.get(title):
            return
        path = await event.download_media()
        new_path = enhancer.enhance_video(path, watermark_text="Luci Premium")
        cta = ai_cta.get_cta(title)
        caption_top = f"🎬 {title}"
        caption_bottom = f"\n\n{cta}"
        button_texts = [
            "🎟 Join Now — UGX 3 500",
            "🔥 Unlock Premium Access",
            "💎 Go HD — Join for UGX 3 500",
            "🚀 Get Full Movies Now",
            "🎬 Become Premium Member"
        ]
        button_label = random.choice(button_texts)
        await event.client.send_message(event.chat_id, caption_top)
        await asyncio.sleep(1)
        await event.client.send_file(
            event.chat_id,
            new_path,
            caption=caption_bottom,
            buttons=[[ (button_label, "pay") ]]
        )
        cache.set(title, True)
