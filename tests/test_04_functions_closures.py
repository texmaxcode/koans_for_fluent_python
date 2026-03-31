from __future__ import annotations

from koans.answers.k04_functions_closures import call_counter, make_multiplier
from tests._koan_assert import KoanTestCase


class TestFunctionsClosures(KoanTestCase):
    def test_make_multiplier(self):
        times3 = make_multiplier(3)
        self.assertKoanEqual(times3(10), 30, hint="Return an inner function that captures `factor`.")

    def test_call_counter_decorator(self):
        @call_counter
        def add(a, b):
            return a + b

        self.assertKoanEqual(add.calls, 0, hint="Initialize `.calls` to 0 on the wrapped function.")
        self.assertKoanEqual(add(1, 2), 3, hint="Wrapper must call original function.")
        self.assertKoanEqual(add.calls, 1, hint="Increment `.calls` each time wrapper is invoked.")
        add(5, 6)
        self.assertKoanEqual(add.calls, 2, hint="Counts should persist across calls (closure or attribute).")

