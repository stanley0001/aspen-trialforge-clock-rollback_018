from __future__ import annotations

import datetime as dt
from typing import Optional

from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    token: str
    role: str


class SubscriptionStatus(BaseModel):
    plan: str
    trial_active: bool
    trial_expires_at: Optional[str]
    paid_until: Optional[str]
    features_enabled: bool


class TimeOverrideRequest(BaseModel):
    timestamp: dt.datetime


class TimeOverrideResponse(BaseModel):
    ok: bool
    clock: str
