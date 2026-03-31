from __future__ import annotations

from collections.abc import Iterable

from koans._todo import todo


def invert_mapping(d: dict):
    """Invert a mapping: values -> list of keys (stable key order).

    Example:
      invert_mapping({"a": 1, "b": 1, "c": 2}) -> {1: ["a","b"], 2:["c"]}
    """
    todo("Implement invert_mapping")


def unique_preserve_order(items: Iterable):
    """Return list with duplicates removed, preserving first-seen order."""
    todo("Implement unique_preserve_order")

