---
name: crossbeam
slug: crossbeam
rank: 44
language: rust
description: Tools for concurrent programming in Rust, including channels, lock-free data structures, and scoped threads.
logo: https://github.com/crossbeam-rs.png?size=96
website: https://docs.rs/crossbeam
github: crossbeam-rs/crossbeam
year: 2015
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: async
tags: [concurrency, channels, lock-free, threads, rust]
frameworks: []
related_libraries: [rayon, tokio]
---

Crossbeam's channels are faster and more flexible than the standard library's, and scoped threads let you borrow local data safely. Rayon builds on its work-stealing deque.

For async code, use Tokio's primitives. Crossbeam shines for CPU-bound and thread-based designs.
