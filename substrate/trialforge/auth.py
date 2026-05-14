from __future__ import annotations

import secrets
from typing import Dict, Optional

from fastapi import Header, HTTPException

from trialforge import models

_tokens: Dict[str, str] = {}  # token -> username


def _clear_tokens() -> None:
    _tokens.clear()


def issue_token(username: str) -> str:
    token = secrets.token_hex(16)
    _tokens[username] = token
    return token


def get_current_user(authorization: Optional[str] = Header(None)) -> models.User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid token")
    token = authorization.removeprefix("Bearer ")
    username = next((u for u, t in _tokens.items() if t == token), None)
    if username is None:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = models.store.get_user(username)
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user
