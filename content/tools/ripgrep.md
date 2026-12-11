---
name: ripgrep
slug: ripgrep
rank: 90
website: https://github.com/BurntSushi/ripgrep
description: Line-oriented search tool that recursively searches directories for a regex, respecting .gitignore, and is much faster than grep.
tool_type: cli
pricing: free
open_source: true
license: MIT OR Unlicense
github: BurntSushi/ripgrep
docs_url: https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md
categories: [cli-utilities]

tags: [grep, search, rust, regex, productivity]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Searches recursively by default and skips ignored files
  - Very fast, using Rust's regex engine and parallelism
  - Searches compressed files and filters by file type
  - Used by VS Code's search and by many coding agents
install: |
  brew install ripgrep
---

ripgrep, invoked as `rg`, is the tool most developers adopt as their `grep` replacement. It searches the current directory recursively, ignores files in `.gitignore`, hidden folders, and binaries by default, and prints results with colors and line numbers. On big codebases it is dramatically faster.

Andrew Gallant built it, and the same regex engine powers other Rust tools. VS Code uses it to power search, and AI coding agents rely on it constantly to find code in your repo, so it is part of many tools you already run.

Its defaults can surprise you when a file you expect is skipped. Use `--no-ignore` or `-uu` to widen the search. Pair it with fzf and fd for a fast terminal workflow.
