---
name: Idris
slug: idris
rank: 21
description: Dependently typed functional language, types can express arbitrary program properties, enabling proof-carrying code.
website: https://idris-lang.org
github: idris-lang/Idris2
year: 2007
paradigm: [functional, dependent-types]
typing: static
compilation: compiled
tags: [dependent-types, functional, type-theory, proof, academic]
---

Idris extends the Curry-Howard correspondence to its logical conclusion, a dependent type system where the distinction between programs and proofs dissolves. You can write a type that says "this function returns a sorted list" and the compiler will enforce it. Idris 2 is built on Quantitative Type Theory and compiles to native code via Chez Scheme.

Idris 2 uses quantitative type theory to track how often values are used, which opens up resource-safe programming. The book Type-Driven Development with Idris introduced many people to the style. It is mostly a research and teaching language, but a good window into dependent types.
