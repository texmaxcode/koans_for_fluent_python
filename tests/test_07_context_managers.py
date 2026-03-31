from __future__ import annotations

from koans.answers.k07_context_managers import managed_list
from tests._koan_assert import KoanTestCase


class TestContextManagers(KoanTestCase):
    def test_managed_list_clears_on_exit(self):
        holder = {}
        with managed_list() as lst:
            lst.extend([1, 2, 3])
            holder["lst"] = lst

        self.assertKoanEqual(
            holder["lst"],
            [],
            hint="On __exit__, clear the same list object that was yielded in __enter__.",
        )

    def test_managed_list_does_not_suppress(self):
        with self.assertRaises(ZeroDivisionError, msg="Koan hint: __exit__ should return False.\n"):
            with managed_list() as lst:
                lst.append(1)
                1 / 0

