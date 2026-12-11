---
name: lazygit
slug: lazygit
rank: 82
website: https://github.com/jesseduffield/lazygit
description: Fast terminal UI for Git that makes staging hunks, rebasing, and resolving conflicts quick and visual.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: jesseduffield/lazygit
docs_url: https://github.com/jesseduffield/lazygit#readme
categories: [version-control]

tags: [git, tui, terminal, rebase, go]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Stage individual lines and hunks with a keypress
  - Interactive rebase, squash, and cherry-pick from a menu
  - Visual branch, stash, and reflog views
  - Customizable keybindings and commands
install: |
  brew install lazygit
---

Lazygit shows your repository state in several panels and lets you act on it with single keys. Staging part of a file, amending a commit, reordering commits in an interactive rebase, and resolving a merge conflict become quick actions instead of memorized flag combinations. People who say they never understood rebase often change their minds after using it.

It is written in Go, starts instantly, and runs inside any terminal or as a pane in Neovim and tmux. Custom commands and a config file let you adapt it to your workflow.

It does not replace learning Git, since it still operates on the same concepts and the same mistakes can happen. The log of what it ran helps you learn the underlying commands. If you prefer a graphical client, GitHub Desktop or Fork may suit you better.
