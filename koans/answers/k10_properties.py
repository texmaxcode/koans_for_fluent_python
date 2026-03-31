from __future__ import annotations

from koans._todo import todo


class Temperature:
    """Temperature stored internally in Celsius.

    Koan goals:
    - expose `.c` property (get/set) validating numeric
    - expose derived `.f` property (get/set) converting properly
    """

    def __init__(self, c: float):
        self._c = c

    @property
    def c(self) -> float:
        todo("Implement getter for c")

    @c.setter
    def c(self, value: float) -> None:
        todo("Implement setter for c with type/NaN validation")

    @property
    def f(self) -> float:
        todo("Implement getter for f")

    @f.setter
    def f(self, value: float) -> None:
        todo("Implement setter for f (convert to c)")

