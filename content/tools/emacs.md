---
name: GNU Emacs
slug: emacs
rank: 64
website: https://www.gnu.org/software/emacs
description: Extensible, self-documenting editor and Lisp environment with decades of packages, from Org mode to Magit.
tool_type: editor
pricing: free
open_source: true
license: GPL-3.0-or-later
docs_url: https://www.gnu.org/software/emacs/manual
categories: [editors-ides]

tags: [emacs, lisp, org-mode, extensible, gnu]
platforms: [windows, macos, linux]
languages: [c]
language: c
features:
  - Everything is customizable through Emacs Lisp
  - Org mode for notes, tasks, and literate programming
  - Magit, a widely praised Git interface
  - Built-in LSP client and tree-sitter support
  - Runs in terminals and as a GUI
install: |
  brew install emacs
---

Emacs is closer to a Lisp machine that happens to edit text than to a normal editor. You can change nearly any behavior while it runs, and a huge library of packages turns it into a mail client, a Git front end, a notebook, or an organizer. Org mode alone keeps many people on it.

Recent versions added a built-in language server client, tree-sitter parsing, and native compilation, which closed gaps with newer editors. Configuration lives in your own Lisp files, so the learning curve is steep but personal.

It rewards patience and punishes casual use. If you enjoy shaping your tools and live in text, it can last a career. If you want sensible defaults on day one, VS Code or Zed will be easier.
