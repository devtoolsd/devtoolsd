---
name: Yazi
slug: yazi
rank: 50
website: https://yazi-rs.github.io
description: Blazing-fast terminal file manager written in Rust with asynchronous I/O, image previews, and Lua plugins.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: sxyazi/yazi
docs_url: https://yazi-rs.github.io/docs/quick-start
categories: [cli-utilities]

tags: [file-manager, tui, rust, previews, plugins]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Fully asynchronous directory loading and previews
  - Image, video, PDF, and archive previews in capable terminals
  - Vim-style keys with tabs and bulk renaming
  - Lua plugin system
install: |
  brew install yazi
---

Yazi is a terminal file manager that stays responsive while it works. Directory listings and previews load asynchronously, so a folder with thousands of files does not freeze the interface. In terminals that support graphics protocols, it previews images, videos, and PDFs inline.

Keys follow Vim conventions, and you can open multiple tabs, select several files, and rename in bulk. A Lua plugin system adds features.

It is heavier to configure than ranger or nnn if you want all the previews working, because it relies on helper programs. For people who spend a lot of time moving files from the terminal, it is the most polished option available.
