---
name: egui
slug: egui
rank: 50
language: rust
description: Immediate-mode GUI library for Rust that runs on native platforms and the web, popular for tools, game debug UIs, and small apps.
logo: https://github.com/emilk.png?size=96
website: https://www.egui.rs
github: emilk/egui
year: 2020
pricing: free
open_source: true
license: MIT OR Apache-2.0
tool_type: desktop
tags: [rust, gui, immediate-mode, webassembly, tools]
related_frameworks: [iced, dioxus, bevy]
features:
  - "Simple code-first API"
  - "Runs on desktop and in the browser through WebAssembly"
  - "eframe for application scaffolding"
  - "Integrates with Bevy and wgpu"
install:
  cargo: "cargo add egui eframe"
---

In immediate-mode GUIs, you describe the interface every frame in code, which is simple to write and reason about. egui is fast to start with and gets used for tools, visualizations, and debug overlays in games.

Its appearance is utilitarian and accessibility support is limited, so it is not meant for polished consumer apps.
