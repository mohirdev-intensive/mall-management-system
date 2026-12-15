from datetime import time

from django.utils import timezone


def is_open(opens_at: time, closes_at: time, now=None) -> bool:
    """True if `now` (Tashkent time) is inside [opens_at, closes_at).

    Supports hours that pass midnight, e.g. 10:00-02:00.
    """
    now = now or timezone.localtime()
    current = now.time().replace(second=0, microsecond=0)
    if opens_at <= closes_at:
        return opens_at <= current < closes_at
    return current >= opens_at or current < closes_at
