from __future__ import annotations

from koans._todo import todo


class managed_list:
    """Context manager that yields a list and clears it on exit."""

    def __enter__(self):
        todo("Implement __enter__")

    def __exit__(self, exc_type, exc, tb):
        todo("Implement __exit__ (must clear list; do not suppress exceptions)")

