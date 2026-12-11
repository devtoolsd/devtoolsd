---
name: Alacritty
slug: alacritty
rank: 64
website: https://alacritty.org
description: Minimalist, GPU-accelerated terminal emulator written in Rust, focused on simplicity and performance.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: alacritty/alacritty
logo: https://github.com/alacritty.png?size=96
docs_url: https://alacritty.org/config-alacritty.html
categories: [terminals]

tags: [terminal, rust, gpu, minimal, toml]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - OpenGL rendering for low latency
  - TOML configuration file
  - Vi mode and regex hints
  - Works well with tmux and Zellij
install: |
  brew install --cask alacritty
---

Alacritty does one job: draw a terminal quickly. It has no tabs, no splits, and no built-in multiplexer, on the theory that tmux, Zellij, or your window manager can handle those. The result is a small, fast program configured with a TOML file.

Developers on tiling window managers on Linux like it for that reason. It also supports vi mode for navigating scrollback and regex hints for clicking URLs.

If you want conveniences out of the box, Ghostty, Kitty, or WezTerm give you more. Alacritty is for people who enjoy a minimal setup and already have a multiplexer in their workflow.
