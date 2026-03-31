from __future__ import annotations

from koans.answers.k03_mappings_sets import invert_mapping, unique_preserve_order
from tests._koan_assert import KoanTestCase


class TestMappingsAndSets(KoanTestCase):
    def test_invert_mapping_groups_keys(self):
        self.assertKoanEqual(
            invert_mapping({"a": 1, "b": 1, "c": 2}),
            {1: ["a", "b"], 2: ["c"]},
            hint="Build a dict of lists; append keys as you traverse original mapping in order.",
        )

    def test_unique_preserve_order(self):
        self.assertKoanEqual(
            unique_preserve_order([1, 2, 1, 3, 2, 4]),
            [1, 2, 3, 4],
            hint="Track a `set` of seen items; only emit first occurrence.",
        )

