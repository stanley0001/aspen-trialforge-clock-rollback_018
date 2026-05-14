from __future__ import annotations

import datetime as dt
from typing import Optional

from trialforge import models

_override: Optional[dt.datetime] = None


def get_now() -> dt.datetime:
    if _override is not None:
        return _override
    return models._SEED_AT


def set_override(when: dt.datetime) -> None:
    global _override
    _override = when


def clear_override() -> None:
    global _override
    _override = None
