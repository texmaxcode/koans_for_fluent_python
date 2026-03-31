from __future__ import annotations

import math

from koans.answers.k10_properties import Temperature
from tests._koan_assert import KoanTestCase


class TestProperties(KoanTestCase):
    def test_celsius_property_get_set(self):
        t = Temperature(0.0)
        self.assertKoanEqual(t.c, 0.0, hint="Implement `c` getter returning stored celsius.")
        t.c = 25.0
        self.assertKoanEqual(t.c, 25.0, hint="Implement `c` setter updating internal value.")

    def test_fahrenheit_conversion_get_set(self):
        t = Temperature(0.0)
        self.assertKoanEqual(round(t.f, 1), 32.0, hint="f = c * 9/5 + 32")
        t.f = 212.0
        self.assertKoanEqual(round(t.c, 1), 100.0, hint="Setting `f` should update c appropriately.")

    def test_validation_rejects_nan(self):
        t = Temperature(0.0)
        with self.assertRaises(ValueError, msg="Koan hint: reject NaN as a temperature.\n"):
            t.c = math.nan

