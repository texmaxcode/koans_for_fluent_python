from __future__ import annotations

from dataclasses import dataclass

from koans._todo import todo


@dataclass(frozen=True, slots=True)
class Vector2D:
    x: float
    y: float

    # Koans:
    # - implement __iter__ so tuple(Vector2D(1,2)) == (1,2)
    # - implement __repr__ to be unambiguous and evaluable-ish: "Vector2D(x=1.0, y=2.0)"
    # - implement __abs__ to return Euclidean magnitude
    # - implement __bool__ consistent with magnitude

    def __iter__(self):
        todo("Implement __iter__")

    def __repr__(self) -> str:
        todo("Implement __repr__")

    def __abs__(self) -> float:
        todo("Implement __abs__")

    def __bool__(self) -> bool:
        todo("Implement __bool__")

