---
name: Ratatui
slug: ratatui
rank: 54
language: rust
description: Rust library for building terminal user interfaces with immediate-mode rendering, a rich widget set, and a large community of apps.
logo: https://github.com/ratatui.png?size=96
website: https://ratatui.rs
github: ratatui/ratatui
year: 2023
pricing: free
open_source: true
license: MIT
tool_type: other
tags: [rust, tui, terminal, widgets, cli]
related_frameworks: [textual, bubble-tea]
features:
  - "Layouts, blocks, tables, charts, and lists"
  - "Backends for crossterm and others"
  - "Immediate-mode rendering model"
  - "Many example apps and templates"
install:
  cargo: "cargo add ratatui"
---

Ratatui is the maintained successor to tui-rs and powers a growing list of terminal tools, including Git clients and system monitors. You redraw the interface each frame from your state, which is simple to reason about.

It handles rendering, and you write the event loop and state management yourself. The community offers templates and a lively set of widgets.
