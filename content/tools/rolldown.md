---
name: Rolldown
slug: rolldown
rank: 50
website: https://rolldown.rs
description: Rust-based bundler with a Rollup-compatible API, built by VoidZero as the future engine behind Vite.
tool_type: build
pricing: free
open_source: true
license: MIT
github: rolldown/rolldown
logo: https://github.com/rolldown.png?size=96
docs_url: https://rolldown.rs
categories: [build-tools]

tags: [rust, bundler, rollup-compatible, vite, voidzero]
platforms: [windows, macos, linux]
company: VoidZero
languages: [rust]
language: rust
features:
  - Rollup plugin API compatibility
  - Parallel, native-speed bundling
  - Built on the Oxc parser and transformer
  - Designed to unify Vite's dev and build pipelines
install: |
  npm install --save-dev rolldown
---

Rolldown is a bundler written in Rust that aims to behave like Rollup but run at the speed of esbuild. VoidZero builds it with the Oxc parser and the plan is for Vite to use it for both development and production, removing the current split between esbuild and Rollup.

The State of JS 2025 survey showed usage jumping from about one percent to ten percent as people tried it through Vite builds. Compatibility with the Rollup plugin ecosystem is a priority, so most plugins should keep working.

It is still maturing, and some edge cases differ from Rollup. Most developers will adopt it indirectly through a Vite upgrade rather than configuring it by hand.
