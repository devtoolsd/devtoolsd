---
name: delta
slug: delta
rank: 62
website: https://dandavison.github.io/delta
description: Syntax-highlighting pager for Git, diff, and grep output, with side-by-side views and word-level highlighting.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: dandavison/delta
docs_url: https://dandavison.github.io/delta
categories: [cli-utilities, version-control]

tags: [git, diff, pager, rust, syntax-highlighting]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Syntax highlighting inside diffs
  - Word-level change highlighting
  - Side-by-side mode and line numbers
  - Configured through .gitconfig
install: |
  brew install git-delta
---

delta makes `git diff` readable. It colors the code with proper syntax highlighting, shows exactly which words changed within a line, and can display two columns side by side. Hook it up as Git's pager with a few lines in `.gitconfig`, and every diff and log improves.

It also works as a pager for grep results and `diff` output and has themes you can adjust.

If you want structure-aware diffs rather than line-based ones, difftastic takes a different approach. Delta is the easy upgrade for a daily Git workflow, installed once and then forgotten.
