---
name: anyhow
slug: anyhow
rank: 68
language: rust
description: Flexible concrete error type for Rust applications, with easy context messages and backtraces.
website: https://docs.rs/anyhow
github: dtolnay/anyhow
year: 2019
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: utility
tags: [errors, rust, context, result, backtrace]
frameworks: []
related_libraries: [thiserror]
---

In application code, you often just want to bubble an error up with a helpful message. `anyhow::Result<T>` accepts any error, and `.context("reading config")` adds a layer of explanation, so a failure prints a readable chain of causes.

It is the usual choice for binaries and scripts, and works with the `?` operator everywhere.

Libraries should not return `anyhow` errors, since callers cannot match on specific variants. Use `thiserror` there. The pairing of the two crates, both by David Tolnay, is the common Rust approach to error handling.
