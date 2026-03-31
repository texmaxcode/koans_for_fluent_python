# “Fluent Python”-style overview (original)

You can think of “fluent” Python as mastering three layers:

## 1) The *language* layer: protocols and built-ins

- Python is driven by **behavioral protocols**: if an object implements the right methods, it works with the right syntax.
- Most “magic” in Python is just special methods cooperating with built-ins like `len`, `iter`, `repr`, and operators.

## 2) The *design* layer: APIs that read naturally

- Favor **small, composable pieces**: iterables, callables, context managers.
- Make errors predictable: don’t surprise callers by swallowing exceptions or mutating inputs unexpectedly.
- Preserve metadata when wrapping callables.

## 3) The *runtime* layer: performance, concurrency, and correctness

- Use laziness (iterators/generators) to control memory and improve streaming behavior.
- Concurrency is a toolbox: threads vs processes vs asyncio depend on blocking vs CPU work.
- Use types as a communication tool: they clarify intent even in a dynamic language.

## How this repo maps to that

- The koans start with **protocols** (data model), then common containers (sequences/mappings), then composition tools (functions/decorators/generators/context managers), and later extend into typing and concurrency.

If you want, tell me your goal (interview prep, writing libraries, performance, async services) and I’ll prioritize the next koan batches accordingly.

