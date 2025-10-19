"""Lightweight in-memory cache with optional TTL support."""

from __future__ import annotations

import threading
import time
from typing import Any, Dict, Optional, Tuple

_Value = Tuple[Any, Optional[float]]
_store: Dict[str, _Value] = {}
_lock = threading.RLock()


def _is_expired(expiry: Optional[float]) -> bool:
    return expiry is not None and time.monotonic() > expiry


def get(key: str) -> Any:
    with _lock:
        value = _store.get(key)
        if not value:
            return None
        payload, expiry = value
        if _is_expired(expiry):
            _store.pop(key, None)
            return None
        return payload


def set(key: str, value: Any, *, ttl: Optional[float] = None) -> None:
    expiry = time.monotonic() + ttl if ttl else None
    with _lock:
        _store[key] = (value, expiry)


def clear() -> None:
    with _lock:
        _store.clear()
