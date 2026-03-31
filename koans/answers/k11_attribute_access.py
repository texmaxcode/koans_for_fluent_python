from __future__ import annotations

from koans._todo import todo


class DotDict:
    """Expose dict keys as attributes (read-only).

    - dd = DotDict({"a": 1})
    - dd.a -> 1
    - dd.missing raises AttributeError (not KeyError)
    """

    def __init__(self, data: dict):
        self._data = dict(data)

    def __getattr__(self, name: str):
        todo("Implement __getattr__ to map missing attrs to dict keys")


class SafeGetattr:
    """Wrap an object and provide defaulting attribute access.

    - SafeGetattr(obj).get('x', default) returns attribute or default
    - do not swallow AttributeError raised *inside* property getters for existing attrs
    """

    def __init__(self, obj):
        self._obj = obj

    def get(self, name: str, default=None):
        todo("Implement get using getattr with default, carefully")

