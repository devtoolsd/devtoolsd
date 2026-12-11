---
name: Ghostty
slug: ghostty
rank: 76
website: https://ghostty.org
description: Fast, feature-rich terminal emulator by Mitchell Hashimoto, written in Zig with native UI on macOS and Linux.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: ghostty-org/ghostty
logo: https://github.com/ghostty-org.png?size=96
docs_url: https://ghostty.org/docs
categories: [terminals]

tags: [terminal, zig, gpu, native, hashimoto]
platforms: [macos, linux]
languages: [zig]
language: zig
features:
  - GPU-accelerated rendering
  - Native Swift UI on macOS and GTK on Linux
  - Tabs, splits, and Kitty graphics protocol support
  - Configuration in a plain text file
  - Library, libghostty, for embedding terminal emulation
install: |
  brew install --cask ghostty
---

Ghostty came from Mitchell Hashimoto, who co-founded HashiCorp, as a passion project to build a terminal that is fast, feature-complete, and native. It reached version 1.0 at the end of 2024 and has quickly become a favorite among developers who want a no-nonsense, good-looking terminal.

It draws with the GPU yet uses real platform widgets for windows and tabs, so it feels at home on both macOS and Linux. Configuration is a simple text file with sensible defaults, so many people use it without changing anything.

Features like split panes are built in, so tmux is optional. The core terminal library, libghostty, is meant to be embedded in other apps, which may spread its engine widely. A Windows version is not available yet.
