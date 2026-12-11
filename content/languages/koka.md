---
name: Koka
slug: koka
rank: 14
description: Research language from Microsoft that tracks side effects in the type system using algebraic effects and handlers.
website: https://koka-lang.github.io
github: koka-lang/koka
year: 2012
paradigm: [functional, effect-oriented]
typing: static
compilation: compiled
tags: [effects, functional, type-theory, research, microsoft]
---

Koka's type system tracks all side effects, exceptions, state, I/O, concurrency, as first-class row-typed effect labels. Algebraic effect handlers provide a structured way to implement custom control flow, coroutines, and exception systems. Koka pioneered Reuse Analysis, a compile-time technique for in-place mutation of functional data structures that Lean 4 and other languages have adopted.

Koka is a research language from Microsoft Research, led by Daan Leijen. It is a good place to see algebraic effects and handlers in a practical form, an idea that has influenced work in other languages. It is not aimed at production use.
