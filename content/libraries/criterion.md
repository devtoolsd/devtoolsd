---
name: Criterion.rs
slug: criterion
rank: 44
language: rust
description: Statistics-driven benchmarking library for Rust that detects performance regressions with confidence intervals and generates reports.
website: https://bheisler.github.io/criterion.rs/book
github: bheisler/criterion.rs
year: 2018
pricing: free
open_source: true
license: Apache-2.0 OR MIT
library_type: testing
tags: [benchmarking, performance, statistics, rust, regression]
frameworks: []
related_libraries: [proptest]
---

Criterion runs your code many times, measures it carefully, and tells you whether a change is real or noise. HTML reports include plots of distributions and comparisons with previous runs.

Benchmarks on shared CI machines are noisy, so compare locally or on dedicated runners. The `divan` crate offers a newer take on benchmarking.
