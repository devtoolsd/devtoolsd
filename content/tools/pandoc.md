---
name: Pandoc
slug: pandoc
rank: 66
website: https://pandoc.org
description: Universal document converter that translates between Markdown, HTML, Word, LaTeX, EPUB, PDF, and dozens of other formats.
tool_type: cli
pricing: free
open_source: true
license: GPL-2.0-or-later
github: jgm/pandoc
docs_url: https://pandoc.org/MANUAL.html
categories: [documentation, cli-utilities]
tags: [conversion, markdown, latex, docx, publishing]
platforms: [macos, linux, windows]
languages: [haskell]
language: haskell
features:
  - Converts between dozens of markup formats
  - Citations and bibliographies
  - Templates and filters in Lua
  - Used for books, papers, and websites
install: |
  brew install pandoc
---

Pandoc is the Swiss Army knife of text formats. `pandoc README.md -o README.docx` produces a Word file, and the same command can create HTML, a LaTeX PDF, or an EPUB. Academics use it for papers with citations, and writers use it for books.

John MacFarlane, a philosophy professor, created it in Haskell. Fidelity between formats depends on how complex your document is, and coding agents often use it to turn Markdown into Word documents.
