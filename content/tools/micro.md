---
name: micro
slug: micro
rank: 40
website: https://micro-editor.github.io
description: Friendly terminal text editor with familiar keybindings, mouse support, and no learning curve, distributed as a single binary.
tool_type: editor
pricing: free
open_source: true
license: MIT
github: micro-editor/micro
docs_url: https://github.com/zyedidia/micro#readme
categories: [editors-ides]

tags: [terminal, editor, go, beginner-friendly]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Ctrl-S, Ctrl-C, and Ctrl-V work as expected
  - Mouse support and multiple cursors
  - Syntax highlighting for many languages
  - Lua plugins
install: |
  brew install micro
---

micro is a terminal editor for people who do not want to learn Vim or Emacs to edit a file over SSH. It uses the keyboard shortcuts you already know, supports the mouse, and highlights syntax for many languages. It ships as a single Go binary with no dependencies.

Plugins in Lua and a small command bar offer more power when you need it, and multiple cursors work in a terminal.

It will not replace a full IDE or the editors with deeper ecosystems, but as a replacement for nano on servers it is hard to fault. Install it on remote machines where you want a gentler editing experience.
