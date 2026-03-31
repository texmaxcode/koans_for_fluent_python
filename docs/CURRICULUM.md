# Curriculum map (original, concept-focused)

This is a **topic map** for advanced, idiomatic Python. It’s designed to mirror the *concept progression* you’d encounter in a “become fluent” style resource, without relying on any specific book text.

## 01. Python data model (protocols)

- **What to learn**
  - “Pythonic” behavior comes from **protocols**, not inheritance: iteration, truthiness, representation, numeric operations.
  - A small set of dunder methods can make custom objects integrate with the language.
- **Koans**
  - `tests/test_01_data_model.py` → implement `Vector2D` in `koans/answers/k01_data_model.py`

## 02. Sequences, slicing, and indexing

- **What to learn**
  - Slice semantics; negative indices; zero-length slices.
  - Writing compact transforms with slicing (when it’s clearer than loops).
- **Koans**
  - `tests/test_02_sequences.py` → `tail`, `chunked`

## 03. Dictionaries, sets, and “thinking in mappings”

- **What to learn**
  - Grouping, inversion, deduplication.
  - When sets are the right tool vs. preserving order.
- **Koans**
  - `tests/test_03_mappings_sets.py` → `invert_mapping`, `unique_preserve_order`

## 04. Functions as objects; closures

- **What to learn**
  - Inner functions capturing free variables (closures).
  - Wrapping behavior while keeping interfaces stable.
- **Koans**
  - `tests/test_04_functions_closures.py` → `make_multiplier`, `call_counter`

## 05. Decorators (correctness + ergonomics)

- **What to learn**
  - Metadata preservation (`functools.wraps`).
  - Parameterized decorators as factories.
  - Retrying safely (don’t swallow unrelated exceptions).
- **Koans**
  - `tests/test_05_decorators.py` → `timed`, `retry`

## 06. Iterators and generators

- **What to learn**
  - Iterator protocol and laziness.
  - `yield from` to express recursive delegation cleanly.
  - Treating some iterables as atomic (e.g., `str`) to avoid “accidental flattening”.
- **Koans**
  - `tests/test_06_iterators_generators.py` → `Countdown`, `flatten`

## 07. Context managers

- **What to learn**
  - Encapsulate setup/teardown; avoid leaks.
  - Decide explicitly whether to suppress exceptions.
- **Koans**
  - `tests/test_07_context_managers.py` → `managed_list`

## 08. Dataclasses and composition

- **What to learn**
  - `@dataclass` for explicit, lightweight models.
  - Prefer composition: an `Order` is made of `LineItem`s.
- **Koans**
  - `tests/test_08_dataclasses_composition.py` → `LineItem`, `Order`

## 09. Structural typing with `Protocol`

- **What to learn**
  - Interfaces expressed as behavior (methods), not base classes.
  - `runtime_checkable` protocols for simple runtime assertions.
- **Koans**
  - `tests/test_09_typing_protocols.py` → `is_nonempty`, `reversed_list`

## 10. Properties and validation

- **What to learn**
  - Hide internal representation; expose stable API.
  - Validation at boundaries (reject NaN, bad types).
- **Koans**
  - `tests/test_10_properties.py` → `Temperature`

## 11. Attribute access patterns

- **What to learn**
  - `__getattr__` for fallback attribute lookup.
  - Avoid masking errors coming from inside properties.
- **Koans**
  - `tests/test_11_attribute_access.py` → `DotDict`, `SafeGetattr`

## 12. Concurrency basics (threads + asyncio)

- **What to learn**
  - Concurrency as a tool: threads for blocking IO, asyncio for cooperative IO.
  - Preserve ordering while executing concurrently.
- **Koans**
  - `tests/test_12_concurrency.py` → `run_in_threads`, `async_gather_map`

## Next batches (planned)

- **Dataclasses + composition**: make objects lightweight and explicit.
- **Structural typing & protocols**: express “duck typing” constraints precisely.
- **Async + concurrency**: understand when to use threads, processes, or asyncio.
- **Performance & memory**: iterators, slots, caching, and profiling-driven choices.

