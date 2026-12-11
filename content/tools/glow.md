---
name: Glow
slug: glow
rank: 46
website: https://github.com/charmbracelet/glow
description: Renders Markdown in the terminal with styling, and includes a TUI for browsing documents.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: charmbracelet/glow
logo: https://github.com/charmbracelet.png?size=96
docs_url: https://github.com/charmbracelet/glow#readme
categories: [cli-utilities]

tags: [markdown, tui, go, charm, docs]
platforms: [macos, linux, windows]
company: Charm
languages: [go]
language: go
features:
  - Styled Markdown with themes
  - Pager mode and file browser
  - Reads from files, stdin, or URLs
  - Works with GitHub README links
install: |
  brew install glow
---

Glow displays Markdown files in your terminal with real formatting: headings, code blocks, tables, and lists. Run `glow README.md` and it renders with colors and a pager, or run `glow` alone to browse documents in the current directory.

It is built with Charm's Bubble Tea libraries and can fetch a README directly from a GitHub URL.

It is a small utility, but reading documentation and agent output files such as notes or plans in the terminal is more pleasant with it. If you write a lot of Markdown, pair it with a live preview in your editor.
