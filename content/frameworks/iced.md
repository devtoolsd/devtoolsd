---
name: iced
slug: iced
rank: 40
language: rust
description: Cross-platform Rust GUI library inspired by Elm, using a model, update, and view architecture, and the base of the COSMIC desktop.
logo: https://github.com/iced-rs.png?size=96
website: https://iced.rs
github: iced-rs/iced
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: desktop
tags: [rust, gui, elm, cross-platform, wgpu]
related_frameworks: [egui, dioxus, tauri]
features:
  - "Elm-style architecture in Rust"
  - "GPU rendering with wgpu"
  - "Widgets and custom styling"
  - "Used by System76's COSMIC desktop"
install:
  cargo: "cargo add iced"
---

iced offers a retained-mode approach with a clear separation between state, messages, and the view. System76 chose it for the COSMIC desktop environment, which brought significant attention and contributions.

It is still pre-1.0, and APIs change between releases. It is attractive for native Rust apps that value structure.
