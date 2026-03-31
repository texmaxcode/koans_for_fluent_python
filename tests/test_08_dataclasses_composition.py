from __future__ import annotations

from koans.answers.k08_dataclasses_composition import LineItem, Order
from tests._koan_assert import KoanTestCase


class TestDataclassesComposition(KoanTestCase):
    def test_line_item_total(self):
        li = LineItem(sku="CHAIR", qty=2, unit_price=49.99)
        self.assertKoanEqual(
            round(li.total(), 2),
            99.98,
            hint="Implement `LineItem.total()` as qty * unit_price.",
        )

    def test_order_is_composition_of_items(self):
        o = Order(id="A100")
        o.add(LineItem("CHAIR", 2, 49.99))
        o.add(LineItem("TABLE", 1, 149.50))
        self.assertKoanEqual(
            round(o.total(), 2),
            round(2 * 49.99 + 149.50, 2),
            hint="Implement `Order.add()` and `Order.total()` by composing over LineItem.",
        )

