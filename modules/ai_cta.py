"""Generate AI-powered calls-to-action for premium upsells."""

from __future__ import annotations

import random
from typing import Optional

from utils import cache, config, http_client

_DEFAULT_CTA = (
    "Watch full HD movies, early drops, and ad-free cinema — join Luci Premium today!"
)
_CACHE_TTL_SECONDS = 6 * 60 * 60


def _build_prompt(title: str) -> str:
    styles = [
        (
            "Convince viewers of '{title}' to join Premium by highlighting HD quality, early"
            " uploads, and exclusive collections. Max 50 words."
        ),
        (
            "Write a short ad inviting fans of '{title}' to join a Premium Movie Group —"
            " mention 2-3 benefits like 1080p, no ads, and rare content. Under 50 words."
        ),
        (
            "Encourage movie lovers to join Premium after watching '{title}'. Mention full HD,"
            " faster access, and hidden gems. Keep it brief and catchy."
        ),
    ]
    return random.choice(styles).format(title=title)


def _fetch_cta(title: str, prompt: str) -> Optional[str]:
    response = http_client.post(
        f"{config.AI_WRITER_URL}/generate",
        {"title": title, "prompt": prompt},
        headers={"X-LUCI-TOKEN": config.SECRET},
    )
    if isinstance(response, dict):
        cta = response.get("cta")
        if isinstance(cta, str) and cta.strip():
            return cta.strip()
    return None


def get_cta(title: str) -> str:
    cached = cache.get(title)
    if cached:
        return cached

    prompt = _build_prompt(title)
    cta = _fetch_cta(title, prompt) or _DEFAULT_CTA
    cache.set(title, cta, ttl=_CACHE_TTL_SECONDS)
    return cta
