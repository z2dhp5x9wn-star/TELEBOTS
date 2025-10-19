"""Payment workflow handlers."""

from __future__ import annotations

import logging
from typing import Any, Dict

from utils import config, http_client

from . import access, logger

PAYMENT_AMOUNT = 3_500
LOGGER = logging.getLogger(__name__)


def _build_payload(user, title: str) -> Dict[str, Any]:
    return {
        "user_id": user.id,
        "username": getattr(user, "username", None),
        "movie_title": title,
        "amount": PAYMENT_AMOUNT,
    }


async def handle_callback(event) -> None:
    user = await event.get_sender()
    title = (event.message.text or "").split("\n", maxsplit=1)[0]
    payload = _build_payload(user, title)
    http_client.post(
        f"{config.PAYMENT_URL}/pay",
        payload,
        headers={"X-LUCI-TOKEN": config.SECRET},
    )
    await event.answer("Payment started, check your phone.")


def handle_webhook(data: Dict[str, Any]) -> None:
    if data.get("status") != "successful":
        LOGGER.info("Ignoring payment webhook with status %s", data.get("status"))
        return

    user_id = data.get("user_id")
    if not user_id:
        LOGGER.warning("Payment webhook missing user_id: %s", data)
        return

    access.add_member(int(user_id))
    logger.log_transaction(data)
