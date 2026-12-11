---
name: thiserror
slug: thiserror
rank: 66
language: rust
description: Derive macro for implementing the standard Error trait on your own error types, with formatted messages and source chaining.
website: https://docs.rs/thiserror
github: dtolnay/thiserror
year: 2019
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: utility
tags: [errors, rust, derive, library, macros]
frameworks: []
related_libraries: [anyhow]
---

When you write a library, callers need to distinguish failure modes, so you define an enum of error variants. `thiserror` writes the boilerplate: add `#[derive(Error)]`, annotate each variant with a message, and use `#[from]` to convert from underlying errors.

It generates normal trait implementations and has no runtime cost beyond what you would write by hand.

Applications that do not need to match on errors can use `anyhow` instead. A common structure is `thiserror` inside library crates and `anyhow` in the final binary.
