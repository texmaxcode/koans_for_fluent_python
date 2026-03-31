from __future__ import annotations

import asyncio
from concurrent.futures import ThreadPoolExecutor

from koans._todo import todo


def run_in_threads(funcs, *, max_workers: int = 4):
    """Run zero-arg callables concurrently in a thread pool.

    Return results in the same order as funcs.
    """
    todo("Implement run_in_threads using ThreadPoolExecutor")


async def async_gather_map(awaitables):
    """Await all awaitables concurrently and return list of results."""
    todo("Implement async_gather_map using asyncio.gather")

