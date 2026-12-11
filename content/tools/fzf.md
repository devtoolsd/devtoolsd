---
name: fzf
slug: fzf
rank: 90
website: https://github.com/junegunn/fzf
description: General-purpose command-line fuzzy finder that filters any list interactively, used for files, history, Git branches, and more.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: junegunn/fzf
docs_url: https://github.com/junegunn/fzf#readme
categories: [cli-utilities]

tags: [fuzzy-finder, go, shell, productivity, interactive]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Interactive fuzzy filter over any piped input
  - Shell keybindings for history, files, and directories
  - Preview window for file contents
  - Integrates with Vim, Neovim, tmux, and Git tools
install: |
  brew install fzf
---

fzf reads lines from standard input and lets you narrow them by typing a few characters in any order. That one idea powers a lot: Ctrl-R becomes a fuzzy history search, Ctrl-T finds files, and scripts can pick a Git branch or Kubernetes pod interactively.

The preview window shows file contents or diffs while you move through candidates, and it has plugins for Vim and Neovim. It starts instantly even with huge lists.

Because it is a building block, you will see it inside many other tools. A few lines of shell glue can turn almost any command into an interactive menu, which is why long-time terminal users call it indispensable.
