---
name: Helix
slug: helix
rank: 60
website: https://helix-editor.com
description: Modal terminal editor written in Rust with built-in language server and tree-sitter support and a select-then-act editing model.
tool_type: editor
pricing: free
open_source: true
license: MPL-2.0
github: helix-editor/helix
logo: https://github.com/helix-editor.png?size=96
docs_url: https://docs.helix-editor.com
categories: [editors-ides]

tags: [modal, terminal, rust, lsp, tree-sitter]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Multiple selections as a core idea
  - Language servers and syntax highlighting work out of the box
  - Fuzzy picker for files, symbols, and diagnostics
  - Minimal configuration in a single TOML file
install: |
  brew install helix
---

Helix is modal like Vim but reverses the order: you select text first, then act on it. Multiple selections are a first-class concept, borrowed from Kakoune, which makes bulk edits feel natural. Language server support, tree-sitter syntax, and a fuzzy picker are included with no plugin setup.

That batteries-included approach appeals to people tired of assembling a Neovim configuration. Settings fit in a short TOML file.

The tradeoff is that it lacks a mature plugin system, so you cannot extend it the way you can Neovim or Emacs, though work in that area is ongoing. If you like the idea of an editor that works well straight away in the terminal, Helix is a joy.
