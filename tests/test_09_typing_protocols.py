from __future__ import annotations

from dataclasses import dataclass

from koans.answers.k09_typing_protocols import SupportsLen, is_nonempty, reversed_list
from tests._koan_assert import KoanTestCase


@dataclass
class Bag:
    items: list[int]

    def __len__(self) -> int:
        return len(self.items)


class CustomReversible:
    def __init__(self, items):
        self._items = list(items)

    def __reversed__(self):
        # returns a list on purpose to keep it simple for the koan
        return list(reversed(self._items))


class TestTypingProtocols(KoanTestCase):
    def test_supports_len_protocol(self):
        self.assertIsInstance(Bag([1, 2, 3]), SupportsLen, msg="Koan hint: runtime_checkable Protocol should work.\n")
        self.assertKoanEqual(is_nonempty(Bag([])), False, hint="Implement is_nonempty using len(x).")
        self.assertKoanEqual(is_nonempty(Bag([1])), True, hint="Non-empty should be True.")

    def test_reversible_protocol(self):
        r = CustomReversible([1, 2, 3])
        self.assertKoanEqual(
            reversed_list(r),
            [3, 2, 1],
            hint="Implement reversed_list by calling reversed protocol and returning a list.",
        )

