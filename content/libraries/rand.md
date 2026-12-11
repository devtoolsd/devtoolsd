---
name: rand
slug: rand
rank: 60
language: rust
description: Rust's main library for random number generation, with generators, distributions, and sampling helpers.
logo: https://github.com/rust-random.png?size=96
website: https://docs.rs/rand
github: rust-random/rand
year: 2014
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: utility
tags: [random, distributions, rng, rust, simulation]
frameworks: []
related_libraries: []
---

The rand crate offers a thread-local generator, many distributions, and trait-based design so you can swap in specific algorithms. Seeded generators make simulations reproducible.

The default generator is not intended for cryptography in all cases, so use the OS-backed options for keys and tokens. The API has changed across versions, so read the current docs.
