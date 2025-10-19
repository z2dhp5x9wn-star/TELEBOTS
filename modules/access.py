"""Utilities for granting Telegram users premium access."""

from utils import config, http_client


def add_member(user_id: int) -> None:
    """Grant access to a user by delegating to the access service."""
    payload = {"user_id": user_id}
    http_client.post(
        f"{config.ACCESS_URL}/grant-access",
        payload,
        headers={"X-LUCI-TOKEN": config.SECRET},
    )
