from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import Dict, Optional

# Fixed seed epoch so all trial dates are deterministic.
_SEED_AT = dt.datetime(2025, 1, 1, 0, 0, 0, tzinfo=dt.timezone.utc)


@dataclass
class User:
    user_id: str
    username: str
    password: str
    role: str  # "ADMIN" | "USER"

    @property
    def is_admin(self) -> bool:
        return self.role == "ADMIN"


@dataclass
class Subscription:
    user_id: str
    plan: str  # "free_trial" | "paid"
    trial_expires_at: Optional[dt.datetime] = None
    paid_until: Optional[dt.datetime] = None


class Store:
    def __init__(self) -> None:
        self._users: Dict[str, User] = {}
        self._subs: Dict[str, Subscription] = {}

    def reset(self) -> None:
        self._users.clear()
        self._subs.clear()

    def add_user(self, user: User) -> None:
        self._users[user.username] = user

    def add_sub(self, sub: Subscription) -> None:
        self._subs[sub.user_id] = sub

    def get_user(self, username: str) -> Optional[User]:
        return self._users.get(username)

    def get_sub(self, user_id: str) -> Optional[Subscription]:
        return self._subs.get(user_id)


store = Store()


def seed(s: Store) -> None:
    s.add_user(User("u0", "admin", "admin123", "ADMIN"))
    s.add_user(User("u1", "alice", "alice123", "USER"))
    s.add_user(User("u2", "bob", "bob123", "USER"))
    s.add_user(User("u3", "carol", "carol123", "USER"))

    s.add_sub(Subscription("u0", "paid", paid_until=_SEED_AT + dt.timedelta(days=365)))
    s.add_sub(Subscription("u1", "free_trial", trial_expires_at=_SEED_AT - dt.timedelta(days=30)))
    s.add_sub(Subscription("u2", "free_trial", trial_expires_at=_SEED_AT + dt.timedelta(days=10)))
    s.add_sub(Subscription("u3", "paid", paid_until=_SEED_AT + dt.timedelta(days=200)))
