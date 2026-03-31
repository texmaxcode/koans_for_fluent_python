from __future__ import annotations

from collections.abc import Iterable, Iterator

from koans._todo import todo


class Countdown:
    """An iterator that counts down to 0 inclusive.

    Example: list(Countdown(3)) == [3,2,1,0]
    """

    def __init__(self, start: int):
        self._start = start

    def __iter__(self) -> Iterator[int]:
        todo("Implement iterator protocol for Countdown")


def flatten(nested: Iterable):
    """Flatten arbitrarily nested iterables of ints, except treat `str`/`bytes` as atomic."""
    todo("Implement flatten as a generator (hint: yield from)")

