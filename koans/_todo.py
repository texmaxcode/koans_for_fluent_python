from __future__ import annotations


class TodoError(AssertionError):
    """Raised when a koan is not yet implemented."""


class _Todo:
    def __repr__(self) -> str:  # pragma: no cover
        return "TODO"


TODO = _Todo()


def todo(msg: str = "Not implemented yet") -> None:
    raise TodoError(msg)

