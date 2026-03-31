from __future__ import annotations

from koans.answers.k02_sequences import chunked, tail
from tests._koan_assert import KoanTestCase


class TestSequences(KoanTestCase):
    def test_tail_uses_slicing(self):
        self.assertKoanEqual(
            tail([1, 2, 3, 4], 2),
            [3, 4],
            hint="Use slicing: seq[-n:] when n>0; handle n==0.",
        )
        self.assertKoanEqual(tail("abcd", 2), "cd", hint="Slicing should preserve string type.")
        self.assertKoanEqual(tail((1, 2, 3), 1), (3,), hint="Slicing should preserve tuple type.")
        self.assertKoanEqual(tail([1, 2], 0), [], hint="Last 0 items is an empty same-kind slice.")

    def test_chunked_yields_chunks(self):
        self.assertKoanEqual(
            list(chunked([1, 2, 3, 4, 5], 2)),
            [[1, 2], [3, 4], [5]],
            hint="Iterate by index steps. Last chunk may be shorter.",
        )

