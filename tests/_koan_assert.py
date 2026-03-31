from __future__ import annotations

import unittest


def koan_hint(msg: str) -> str:
    return (
        "\n\n"
        "=== Koan hint ===\n"
        f"{msg}\n"
        "=================\n"
    )


class KoanTestCase(unittest.TestCase):
    def assertKoanEqual(self, a, b, hint: str) -> None:
        self.assertEqual(a, b, msg=koan_hint(hint))

