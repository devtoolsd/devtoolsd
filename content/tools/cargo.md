---
name: Cargo
slug: cargo
rank: 90
website: https://doc.rust-lang.org/cargo
description: Rust's build system and package manager, handling dependencies, builds, tests, and publishing to crates.io.
tool_type: build
pricing: free
open_source: true
license: MIT OR Apache-2.0
github: rust-lang/cargo
logo: https://github.com/rust-lang.png?size=96
docs_url: https://doc.rust-lang.org/cargo
categories: [package-managers, build-tools]

tags: [rust, packages, crates, build, workspaces]
platforms: [windows, macos, linux]
languages: [rust]
language: rust
features:
  - cargo build, run, test, and bench
  - Cargo.toml and Cargo.lock for reproducible builds
  - Workspaces and features for conditional compilation
  - Subcommands such as clippy and fmt
  - crates.io registry
install: |
  curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
---

Cargo is often named as one of the reasons developers enjoy Rust. One tool creates a project, fetches dependencies, compiles, runs tests, generates documentation, and publishes to crates.io, all driven by a readable `Cargo.toml`. You rarely have to think about build configuration.

Features let crates expose optional functionality, workspaces group related packages, and subcommands like `cargo clippy` and `cargo fmt` plug in linting and formatting. Third-party extensions, including cargo-nextest and cargo-deny, are popular.

The main complaint is compile time, since Rust is slow to build, though incremental builds, caching, and faster linkers help. Cargo is installed through rustup, which also manages toolchain versions.
