from __future__ import annotations

from koans.answers.k11_attribute_access import DotDict, SafeGetattr
from tests._koan_assert import KoanTestCase


class HasProperty:
    @property
    def boom(self):
        raise AttributeError("raised from inside property")


class TestAttributeAccess(KoanTestCase):
    def test_dotdict_attribute_access(self):
        dd = DotDict({"a": 1, "b": 2})
        self.assertKoanEqual(dd.a, 1, hint="Implement __getattr__ for missing attributes.")
        self.assertKoanEqual(dd.b, 2, hint="Map key -> attribute.")
        with self.assertRaises(AttributeError, msg="Koan hint: missing attribute must raise AttributeError.\n"):
            _ = dd.c

    def test_safe_getattr_defaults(self):
        dd = DotDict({"a": 1})
        s = SafeGetattr(dd)
        self.assertKoanEqual(s.get("a", 0), 1, hint="Existing attrs should be returned.")
        self.assertKoanEqual(s.get("missing", 99), 99, hint="Missing attrs should return default.")

    def test_safe_getattr_does_not_mask_inner_attributeerror(self):
        s = SafeGetattr(HasProperty())
        with self.assertRaises(AttributeError, msg="Koan hint: don't mask AttributeError from inside property.\n"):
            # attribute exists, but access raises; should propagate
            s.get("boom", "default")

