---
name: rustup
slug: rustup
rank: 72
website: https://rustup.rs
description: Installer and toolchain manager for Rust that switches between stable, beta, and nightly compilers and adds targets and components.
tool_type: build
pricing: free
open_source: true
license: Apache-2.0 OR MIT
github: rust-lang/rustup
logo: https://github.com/rust-lang.png?size=96
docs_url: https://rust-lang.github.io/rustup
categories: [package-managers, build-tools]
tags: [rust, toolchain, installer, versions, cross-compilation]
platforms: [linux, macos, windows]
languages: [rust]
language: rust
features:
  - Installs and updates the Rust toolchain
  - Pin versions per project with rust-toolchain.toml
  - Adds cross-compilation targets
  - Manages Clippy, rustfmt, and rust-analyzer components
install: |
  curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
---

rustup is the recommended way to install Rust. One command gets the compiler and Cargo, and later you can switch to nightly for an experimental feature or add a target such as `wasm32-unknown-unknown`.

A `rust-toolchain.toml` file in your project pins the version so everyone and CI use the same compiler. Distribution packages lag behind, which is why most developers use rustup instead.
