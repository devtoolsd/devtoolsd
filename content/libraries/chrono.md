---
name: chrono
slug: chrono
rank: 58
language: rust
description: Date and time library for Rust with timezone-aware types, formatting, parsing, and arithmetic.
logo: https://github.com/chronotope.png?size=96
website: https://docs.rs/chrono
github: chronotope/chrono
year: 2014
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: utility
tags: [dates, time, timezones, parsing, rust]
frameworks: []
related_libraries: [serde]
---

Chrono is the long-established crate for working with dates in Rust. It integrates with Serde and SQLx, which makes it the default for many web services.

The `time` and `jiff` crates are modern alternatives with different designs. Choose one and stay consistent, since mixing types adds conversions.
