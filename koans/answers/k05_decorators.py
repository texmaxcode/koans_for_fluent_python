from __future__ import annotations

import time

from koans._todo import todo


def timed(fn):
    """Decorator that measures runtime and exposes `.last_elapsed` in seconds."""
    todo("Implement timed decorator preserving __name__ and __doc__")


def retry(*, attempts: int, delay_s: float = 0.0, exc: type[BaseException] = Exception):
    """Parameterized decorator: retry failing function.

    - retries up to `attempts`
    - only catches `exc`
    - sleeps `delay_s` between attempts
    """
    todo("Implement retry decorator factory")

