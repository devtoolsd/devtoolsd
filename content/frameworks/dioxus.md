---
name: Dioxus
slug: dioxus
rank: 52
language: rust
description: Rust framework for building web, desktop, and mobile apps with a React-like component model and hot reloading.
logo: https://github.com/DioxusLabs.png?size=96
website: https://dioxuslabs.com
github: DioxusLabs/dioxus
year: 2021
pricing: free
open_source: true
license: MIT OR Apache-2.0
tool_type: web
tags: [rust, ui, cross-platform, wasm, desktop]
related_frameworks: [leptos, tauri, flutter]
features:
  - "RSX syntax and hooks similar to React"
  - "Targets web, desktop, and mobile from one codebase"
  - "Subsecond hot patching of Rust code"
  - "Fullstack mode with server functions"
install:
  cargo: "cargo install dioxus-cli"
---

Dioxus offers a React-like experience in Rust. Components are functions returning `rsx!` markup, state lives in signals and hooks, and the same code can run in a browser, in a desktop window, or on a phone. A dedicated CLI provides a dev server with hot reload.

Its fullstack mode adds server functions and server-side rendering, and its hot patching of Rust code is a notable innovation for iteration speed.

Mobile support and the renderer ecosystem are younger than Flutter's or React Native's. It is attractive for Rust teams who want one language across platforms and are comfortable being early adopters.
