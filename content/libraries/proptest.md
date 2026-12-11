---
name: proptest
slug: proptest
rank: 40
language: rust
description: Property-based testing framework for Rust inspired by Hypothesis, with composable strategies and automatic shrinking of failing cases.
logo: https://github.com/proptest-rs.png?size=96
website: https://proptest-rs.github.io/proptest
github: proptest-rs/proptest
year: 2017
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: testing
tags: [property-based-testing, fuzzing, rust, strategies, shrinking]
frameworks: []
related_libraries: [hypothesis]
---

Proptest generates inputs from strategies you define and shrinks any failures to a minimal example. It excels at testing parsers, serializers, and data structures.

It complements example-based tests. Coverage-guided fuzzers like cargo-fuzz explore deeper in security-sensitive code.
