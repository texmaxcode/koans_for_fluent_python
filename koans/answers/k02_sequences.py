from __future__ import annotations

from koans._todo import todo


def tail(seq, n: int):
    """Return last n items from seq as same type when reasonable.

    Examples:
      tail([1,2,3,4], 2) -> [3,4]
      tail("abcd", 2) -> "cd"
      tail((1,2,3), 1) -> (3,)
    """
    todo("Implement tail using slicing")


def chunked(seq, size: int):
    """Yield successive chunks from seq (sequence protocol).

    Example: list(chunked([1,2,3,4,5], 2)) == [[1,2],[3,4],[5]]
    """
    todo("Implement chunked")

