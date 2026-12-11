---
name: regex
slug: regex
rank: 64
language: rust
description: Rust crate for regular expressions that guarantees linear-time matching, with Unicode support and no backtracking surprises.
logo: https://github.com/rust-lang.png?size=96
website: https://docs.rs/regex
github: rust-lang/regex
year: 2014
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: utility
tags: [regex, text, unicode, performance, rust]
frameworks: []
related_libraries: [serde]
---

Rust's regex engine avoids catastrophic backtracking by design, which makes it safe on untrusted input. It powers ripgrep, and Andrew Gallant's work on it influenced other languages.

It lacks features that require backtracking, such as lookaround and backreferences, and the `fancy-regex` crate adds them when needed.
