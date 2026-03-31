from __future__ import annotations

from typing import Protocol, TypeVar, runtime_checkable

from koans._todo import todo

T = TypeVar("T")


@runtime_checkable
class SupportsLen(Protocol):
    def __len__(self) -> int: ...


def is_nonempty(x: SupportsLen) -> bool:
    """Return True if object has non-zero length."""
    todo("Implement is_nonempty using len(x) > 0")


class Reversible(Protocol[T]):
    def __reversed__(self) -> "list[T]": ...


def reversed_list(x: Reversible[T]) -> list[T]:
    """Call reversed protocol and normalize to list."""
    todo("Implement reversed_list")

