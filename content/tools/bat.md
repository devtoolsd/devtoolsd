---
name: bat
slug: bat
rank: 76
website: https://github.com/sharkdp/bat
description: A cat clone with syntax highlighting, line numbers, and Git integration, written in Rust.
tool_type: cli
pricing: free
open_source: true
license: MIT OR Apache-2.0
github: sharkdp/bat
docs_url: https://github.com/sharkdp/bat#readme
categories: [cli-utilities]

tags: [cat, syntax-highlighting, rust, pager, git]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Syntax highlighting for hundreds of languages
  - Shows Git modifications in the margin
  - Pages long output automatically
  - Works as a previewer for fzf and a pager for man
install: |
  brew install bat
---

bat displays files the way you would want them in a terminal: colored syntax, line numbers, and a marker in the margin for lines changed since the last commit. It pipes to a pager when the output is long, and behaves like `cat` when piped, so it is safe to alias.

It is also a nice previewer for fzf and a drop-in pager for man pages and Git diffs when combined with delta.

It is a small convenience, but one that makes reading config files and logs more pleasant. On some Debian-based systems the binary is named `batcat`.
