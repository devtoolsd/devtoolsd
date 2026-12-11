---
name: fish
slug: fish
rank: 70
website: https://fishshell.com
description: Friendly interactive shell with autosuggestions, syntax highlighting, and sensible defaults, now rewritten in Rust.
tool_type: cli
pricing: free
open_source: true
license: GPL-2.0
github: fish-shell/fish-shell
logo: https://github.com/fish-shell.png?size=96
docs_url: https://fishshell.com/docs/current
categories: [shells]

tags: [shell, autosuggestions, rust, interactive]
platforms: [macos, linux]
languages: [rust]
language: rust
features:
  - Suggests commands from history as you type
  - Syntax highlighting and clear error colors
  - Web-based configuration and good completions
  - Cleaner scripting syntax than POSIX shells
install: |
  brew install fish
---

Fish prioritizes a good experience out of the box. As you type, it suggests commands from history in gray text, highlights invalid commands in red, and offers completions that work with no setup. You rarely need a framework or a config file to be comfortable.

Its scripting language is not POSIX compatible. Some syntax differs from Bash, so scripts you copy from the web may need translation, and you generally keep scripts in `sh` or `bash`. Version 4, released in 2025, replaced the C++ code with Rust.

Many developers use fish interactively and write scripts in Bash. If you value sane defaults and are willing to adjust to a few differences, it is the most pleasant shell for daily use.
