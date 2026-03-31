from __future__ import annotations

import asyncio
import time

from koans.answers.k12_concurrency import async_gather_map, run_in_threads
from tests._koan_assert import KoanTestCase


class TestConcurrency(KoanTestCase):
    def test_run_in_threads_preserves_order(self):
        def f1():
            time.sleep(0.02)
            return "a"

        def f2():
            time.sleep(0.01)
            return "b"

        self.assertKoanEqual(
            run_in_threads([f1, f2], max_workers=2),
            ["a", "b"],
            hint="Run both callables concurrently, but return results in input order.",
        )

    def test_async_gather_map(self):
        async def a(x):
            await asyncio.sleep(0.01)
            return x * 2

        async def main():
            # Build awaitables inside the running loop to avoid "coroutine was never awaited"
            # warnings when this koan intentionally fails early.
            aws = [a(1), a(2), a(3)]
            try:
                return await async_gather_map(aws)
            except BaseException:
                for aw in aws:
                    # If `async_gather_map` fails before awaiting, close coroutines to avoid warnings.
                    close = getattr(aw, "close", None)
                    if close is not None:
                        close()
                raise

        out = asyncio.run(main())
        self.assertKoanEqual(out, [2, 4, 6], hint="Use asyncio.gather to await concurrently.")

