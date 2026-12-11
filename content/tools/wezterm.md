---
name: WezTerm
slug: wezterm
rank: 58
website: https://wezterm.org
description: GPU-accelerated terminal and multiplexer written in Rust, configured in Lua with SSH and serial support built in.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: wezterm/wezterm
logo: https://github.com/wezterm.png?size=96
docs_url: https://wezterm.org/config/files.html
categories: [terminals]

tags: [terminal, rust, lua, multiplexer, cross-platform]
platforms: [macos, linux, windows]
languages: [rust, lua]
language: rust
features:
  - Built-in multiplexer with tabs and panes
  - Lua configuration with full scripting
  - Native SSH and serial connections
  - Consistent behavior on Windows, macOS, and Linux
install: |
  brew install --cask wezterm
---

WezTerm combines a terminal and a multiplexer in one cross-platform program. Its Lua configuration is the star: you can script key bindings, status bars, and layouts, and share the same config across Windows, macOS, and Linux machines, which is rare for terminals.

It supports ligatures, images, SSH domains that attach to remote sessions, and serial ports.

Updates have slowed at times, and the project is largely driven by one maintainer, which concerns some users. It remains popular among people who like to program their terminal and want parity across operating systems.
