---
name: clap
slug: clap
rank: 82
language: rust
description: The most popular command-line argument parser for Rust, with derive macros, subcommands, completions, and polished help output.
logo: https://github.com/clap-rs.png?size=96
website: https://docs.rs/clap
github: clap-rs/clap
year: 2015
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: cli
tags: [cli, rust, arguments, derive, completions]
frameworks: []
related_libraries: [cobra, click]
---

clap lets you describe a CLI as a Rust struct. Derive a `Parser`, add field attributes for flags and defaults, and you get parsing, validation, help text, and shell completions. Subcommands map to enums, which makes complex tools like cargo-style CLIs easy.

Almost every command-line tool in the Rust ecosystem uses it, including ripgrep's cousins and many in this directory.

Compile times grow with the derive feature, and for tiny programs a lighter crate like pico-args may do. For anything user-facing, the polish of its errors and help output is worth the cost.
