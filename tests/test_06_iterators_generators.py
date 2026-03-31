from __future__ import annotations

from koans.answers.k06_iterators_generators import Countdown, flatten
from tests._koan_assert import KoanTestCase


class TestIteratorsGenerators(KoanTestCase):
    def test_countdown_iterator(self):
        self.assertKoanEqual(
            list(Countdown(3)),
            [3, 2, 1, 0],
            hint="Implement `__iter__` returning an iterator that yields start..0.",
        )

    def test_flatten_nested(self):
        data = [1, [2, 3, [4, 5]], 6]
        self.assertKoanEqual(
            list(flatten(data)),
            [1, 2, 3, 4, 5, 6],
            hint="Use `yield from` for nested iterables; be careful with strings/bytes.",
        )
        self.assertKoanEqual(
            list(flatten([1, "ab", [2]])),
            [1, "ab", 2],
            hint="Treat str/bytes as atomic values, not iterables to flatten.",
        )

