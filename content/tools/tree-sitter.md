---
name: Tree-sitter
slug: tree-sitter
rank: 62
website: https://tree-sitter.github.io/tree-sitter
description: Incremental parsing library that builds a concrete syntax tree for source code and updates it efficiently as you edit, used by editors and tools.
tool_type: build
pricing: free
open_source: true
license: MIT
github: tree-sitter/tree-sitter
logo: https://github.com/tree-sitter.png?size=96
docs_url: https://tree-sitter.github.io/tree-sitter
categories: [build-tools, code-quality]
tags: [parser, syntax, incremental, editors, highlighting]
platforms: [linux, macos, windows]
languages: [rust, c]
language: rust
features:
  - Grammars for over a hundred languages
  - Incremental reparsing in milliseconds
  - Error recovery for incomplete code
  - Bindings for many languages
install: |
  npm install tree-sitter
---

Tree-sitter parses code into a syntax tree and keeps it up to date as you type, using the previous tree to avoid reparsing everything. Editors such as Neovim, Zed, Helix, and Emacs use it for highlighting and code navigation, and tools like difftastic and ast-grep build on it.

It handles broken code gracefully, which is essential for editors. Max Brunsfeld created it at GitHub, and the grammar ecosystem is large. It is also useful for coding agents that need structural views of code.
