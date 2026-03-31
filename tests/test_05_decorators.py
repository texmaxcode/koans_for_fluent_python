from __future__ import annotations

import time

from koans.answers.k05_decorators import retry, timed
from tests._koan_assert import KoanTestCase


class TestDecorators(KoanTestCase):
    def test_timed_decorator_exposes_elapsed(self):
        @timed
        def work():
            time.sleep(0.01)
            return "ok"

        out = work()
        self.assertKoanEqual(out, "ok", hint="Decorator must return the underlying function result.")
        self.assertTrue(
            getattr(work, "last_elapsed", None) is not None,
            msg="Koan hint: timed() should attach `.last_elapsed` to the wrapper.\n",
        )
        self.assertTrue(work.last_elapsed >= 0.0)
        self.assertKoanEqual(work.__name__, "work", hint="Use functools.wraps to preserve metadata.")

    def test_retry_retries_on_expected_exception(self):
        state = {"n": 0}

        @retry(attempts=3, delay_s=0.0, exc=ValueError)
        def flaky():
            state["n"] += 1
            if state["n"] < 3:
                raise ValueError("nope")
            return "ok"

        self.assertKoanEqual(
            flaky(),
            "ok",
            hint="Retry must call the function up to `attempts` times, then return success.",
        )
        self.assertKoanEqual(state["n"], 3, hint="Should have taken 3 attempts to succeed.")

    def test_retry_does_not_catch_other_exceptions(self):
        @retry(attempts=5, delay_s=0.0, exc=ValueError)
        def boom():
            raise RuntimeError("different")

        with self.assertRaises(RuntimeError, msg="Koan hint: only catch the configured exception type.\n"):
            boom()

