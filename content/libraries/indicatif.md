---
name: indicatif
slug: indicatif
rank: 46
language: rust
description: Rust library for command-line progress bars and spinners, with templates and support for multiple concurrent bars.
logo: https://github.com/console-rs.png?size=96
website: https://docs.rs/indicatif
github: console-rs/indicatif
year: 2017
pricing: free
open_source: true
license: MIT
library_type: cli
tags: [progress-bar, cli, spinner, terminal, rust]
frameworks: []
related_libraries: [clap]
---

Indicatif draws progress bars that update smoothly and play nicely with logging. You can nest multiple bars for parallel tasks, a feature used by cargo-like tools.

It pairs well with clap for argument parsing. Hide bars when output is not a terminal so logs stay clean.
