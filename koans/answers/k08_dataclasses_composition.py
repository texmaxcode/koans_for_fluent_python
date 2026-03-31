from __future__ import annotations

from dataclasses import dataclass, field

from koans._todo import todo


@dataclass(frozen=True, slots=True)
class LineItem:
    sku: str
    qty: int
    unit_price: float

    def total(self) -> float:
        todo("Implement total() as qty * unit_price")


@dataclass(slots=True)
class Order:
    """An order composed of line items."""

    id: str
    items: list[LineItem] = field(default_factory=list)

    def add(self, item: LineItem) -> None:
        todo("Append item to items")

    def total(self) -> float:
        todo("Sum item.total() across items")

