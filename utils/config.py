"""Configuration helpers sourced from environment variables."""

from __future__ import annotations

import os
from functools import lru_cache
from typing import Optional

from dotenv import load_dotenv

load_dotenv()


def _get_env(name: str, default: Optional[str] = None) -> str:
    value = os.getenv(name, default)
    if value is None or value == "":
        if default is not None:
            return default
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


@lru_cache
def _api_id() -> int:
    value = _get_env("API_ID")
    try:
        return int(value)
    except ValueError as exc:
        raise RuntimeError("API_ID must be an integer") from exc


API_ID = _api_id()
API_HASH = _get_env("API_HASH")
BOT_TOKEN = _get_env("BOT_TOKEN")
SECRET = _get_env("LUCI_SECRET", os.getenv("SECRET"))
AI_WRITER_URL = _get_env("AI_WRITER_URL", "http://localhost:8000")
PAYMENT_URL = _get_env("PAYMENT_URL", "http://localhost:8080")
ACCESS_URL = _get_env("ACCESS_URL", "http://localhost:8081")
LOGGER_URL = _get_env("LOGGER_URL", "http://localhost:8082")
