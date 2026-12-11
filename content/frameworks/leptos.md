---
name: Leptos
slug: leptos
rank: 50
language: rust
description: Full-stack Rust web framework with fine-grained reactivity, server functions, and server-side rendering with hydration.
logo: https://github.com/leptos-rs.png?size=96
website: https://leptos.dev
github: leptos-rs/leptos
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [rust, wasm, fullstack, reactive, ssr]
related_frameworks: [dioxus, solid, axum]
features:
  - "Signals-based reactivity similar to SolidJS"
  - "Server functions that call backend code from the client"
  - "SSR, streaming, and hydration"
  - "Works with Axum and Actix"
install:
  cargo: "cargo install cargo-leptos"
---

Leptos brings Solid-style signals to Rust. You write components as functions with a JSX-like `view!` macro, and updates touch only the DOM nodes that depend on changed values. Server functions let you write a function that runs on the server and call it from the browser.

It supports server-side rendering with hydration and runs on Axum or Actix, so you can build a whole application in one language. Compiling to WebAssembly keeps the client fast.

Compile times and WebAssembly bundle sizes are the main costs, and the ecosystem is much smaller than JavaScript's. It appeals to Rust developers who want to avoid switching languages for the front end.
