"""Thin wrapper around the transaction logging service."""

from utils import config, http_client


def log_transaction(data: dict) -> None:
    """Forward a successful transaction to the logging service."""
    http_client.post(
        f"{config.LOGGER_URL}/log",
        data,
        headers={"X-LUCI-TOKEN": config.SECRET},
    )
