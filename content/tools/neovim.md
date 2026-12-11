---
name: Neovim
slug: neovim
rank: 80
website: https://neovim.io
description: Hyperextensible Vim-based text editor with Lua scripting, built-in language server support, and a large plugin ecosystem.
tool_type: editor
pricing: free
open_source: true
license: Apache-2.0
github: neovim/neovim
logo: https://upload.wikimedia.org/wikipedia/commons/4/4f/Neovim-logo.svg
docs_url: https://neovim.io/doc
categories: [editors-ides, cli-utilities]
tags: [vim, modal, lua, lsp, terminal, tree-sitter]
platforms: [windows, macos, linux]
languages: [c, lua]
language: c
featured: false
features:
  - Modal editing with the full Vim command language
  - Lua as a first-class scripting and configuration language
  - Built-in LSP client and tree-sitter syntax parsing
  - Asynchronous jobs and an embeddable API for UIs
  - Large plugin ecosystem, plus distributions like LazyVim and Kickstart
install: |
  brew install neovim
---

Neovim began in 2014 as a refactoring of Vim aimed at making the codebase easier to extend. It kept the modal editing model that makes Vim fast once you learn it, and added an asynchronous architecture, a proper API for embedding, and Lua as a serious configuration language. Those choices attracted plugin authors, and most new Vim-style plugins target it first.

Modern Neovim ships with a language server client and tree-sitter, so completion, diagnostics, and accurate highlighting work without heavy setup. Starter configurations such as Kickstart and distributions like LazyVim give you a working IDE-like setup in an afternoon, which softens the old advice that you must build everything yourself.

It rewards people who like shaping their tools and live in the terminal, including inside tmux next to a coding agent. If you want an editor that works well without configuration, Zed, Helix, or VS Code will be easier. Learn the Vim motions even if you use another editor, since nearly all of them offer a Vim mode.
