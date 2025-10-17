from utils import cache, http_client, config
import random

def get_cta(title):
    if cache.get(title):
        return cache.get(title)
    styles = [
        f"Convince viewers of '{title}' to join Premium by highlighting HD quality, early uploads, and exclusive collections. Max 50 words.",
        f"Write a short ad inviting fans of '{title}' to join a Premium Movie Group — mention 2-3 benefits like 1080p, no ads, and rare content. Under 50 words.",
        f"Encourage movie lovers to join Premium after watching '{title}'. Mention full HD, faster access, and hidden gems. Keep it brief and catchy."
    ]
    prompt = random.choice(styles)
    payload = {"title": title, "prompt": prompt}
    res = http_client.post(f"{config.AI_WRITER_URL}/generate", payload, headers={"X-LUCI-TOKEN": config.SECRET})
    cta = res.get("cta", "Watch full HD movies, early drops, and ad-free cinema — join Luci Premium today!")
    cache.set(title, cta)
    return cta
