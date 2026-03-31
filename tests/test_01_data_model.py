from __future__ import annotations

import math

from koans.answers.k01_data_model import Vector2D
from tests._koan_assert import KoanTestCase


class TestDataModel(KoanTestCase):
    def test_iter_protocol(self):
        v = Vector2D(1.0, 2.0)
        self.assertKoanEqual(
            tuple(v),
            (1.0, 2.0),
            hint="Implement `Vector2D.__iter__` so the object can be unpacked and iterated.",
        )

    def test_repr_is_unambiguous(self):
        v = Vector2D(1.0, 2.0)
        self.assertKoanEqual(
            repr(v),
            "Vector2D(x=1.0, y=2.0)",
            hint="Implement `__repr__` to help debugging. Prefer a constructor-like representation.",
        )

    def test_abs_is_magnitude(self):
        v = Vector2D(3.0, 4.0)
        self.assertKoanEqual(
            abs(v),
            5.0,
            hint="Implement `__abs__` returning Euclidean magnitude: sqrt(x*x + y*y).",
        )
        self.assertTrue(math.isclose(abs(Vector2D(0.0, 0.0)), 0.0))

    def test_bool_is_consistent(self):
        self.assertKoanEqual(
            bool(Vector2D(0.0, 0.0)),
            False,
            hint="Implement `__bool__` so zero-vector is falsy; non-zero truthy.",
        )
        self.assertKoanEqual(bool(Vector2D(0.0, 1.0)), True, hint="Non-zero vectors should be truthy.")

