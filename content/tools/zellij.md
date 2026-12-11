---
name: Zellij
slug: zellij
rank: 60
website: https://zellij.dev
description: Terminal workspace and multiplexer written in Rust with friendly defaults, layouts, and WebAssembly plugins.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: zellij-org/zellij
logo: https://github.com/zellij-org.png?size=96
docs_url: https://zellij.dev/documentation
categories: [terminals]

tags: [terminal, multiplexer, rust, layouts, wasm]
platforms: [macos, linux]
languages: [rust]
language: rust
features:
  - Discoverable keybinding hints at the bottom of the screen
  - Declarative layouts in KDL
  - Floating panes and session resurrection
  - Plugins compiled to WebAssembly
install: |
  brew install zellij
---

Zellij takes the idea of tmux and designs it for people who do not want to memorize key chords. A status bar shows which keys do what in each mode, floating panes pop up on demand, and layouts are described in a simple file you can commit to a project.

Plugins compile to WebAssembly, so extending it works in any language that targets Wasm. Sessions can be resurrected after a restart.

tmux is still more common on servers, and Zellij's defaults can clash with editor keybindings, though modes are configurable. If you are new to multiplexers, it is an easy way in.
