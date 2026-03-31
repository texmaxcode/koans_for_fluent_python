# Overview (concept-based)

This koans set targets **practical Python fluency**: understanding how the language behaves, how to design small but expressive APIs, and how to read/write “Pythonic” code that is predictable and maintainable.

## Core themes

- **The data model (dunder methods)**: Python is driven by protocols—iteration, representation, numeric operations, truthiness, attribute access. Implementing a few special methods can make your objects feel native.
- **Sequences and slicing**: indexing, slices, `__getitem__`, and small “sequence tricks” let you write compact but readable transforms.
- **Mappings and sets**: dictionaries are a central abstraction. Patterns like grouping, inversion, deduplication, and counting show up everywhere.
- **Functions as first-class objects**: higher-order functions, closures, and callables enable elegant configuration and composition.
- **Decorators**: a disciplined way to wrap behavior (instrumentation, caching, retries) while preserving metadata and correctness.
- **Iterators and generators**: lazy pipelines, streaming transforms, and clean traversal logic using `yield` and `yield from`.
- **Context managers**: safe setup/teardown patterns, encapsulating resource lifetimes.
- **(Later koans)**: `dataclasses`, structural typing, concurrency primitives, async IO, and performance-aware patterns.

## How to use this repo

1. Run the tests.
2. Read the failure hint.
3. Implement the missing code in `koans/answers/`.
4. Repeat until green.

## What this is not

- It is not a reproduction of any specific book text.
- It does not try to be encyclopedic; it tries to be **hands-on** and “sticky.”

