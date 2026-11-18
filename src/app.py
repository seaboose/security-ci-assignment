from __future__ import annotations


def normalize_username(value: str) -> str:
    """Return a trimmed, lowercase username or raise for an empty value."""
    username = value.strip().lower()
    if not username:
        raise ValueError("username cannot be empty")
    return username
