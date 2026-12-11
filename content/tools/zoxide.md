---
name: zoxide
slug: zoxide
rank: 74
website: https://github.com/ajeetdsouza/zoxide
description: Smarter cd command that learns your most-used directories and jumps to them with a few characters.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: ajeetdsouza/zoxide
docs_url: https://github.com/ajeetdsouza/zoxide#readme
categories: [shells]

tags: [navigation, cd, rust, productivity, frecency]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - z foo jumps to the best matching directory
  - Ranks by frequency and recency
  - Interactive selection with fzf
  - Works with every common shell
install: |
  brew install zoxide
---

zoxide watches where you `cd` and builds a ranking by frequency and recency. After a while, `z api` takes you to `~/code/work/billing-api` no matter where you are, and `zi` opens an interactive picker when several directories match.

It is written in Rust, starts instantly, and works with Bash, Zsh, Fish, PowerShell, and more. You can alias `cd` to it.

It is one of those tools that you install once and then forget, until you use a machine without it. Pair it with fzf and ripgrep for a fast terminal navigation setup.
