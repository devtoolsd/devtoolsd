---
name: Difftastic
slug: difftastic
rank: 44
website: https://difftastic.wilfred.me.uk
description: Structural diff tool that understands syntax, comparing code by its tree structure instead of line by line.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: Wilfred/difftastic
docs_url: https://difftastic.wilfred.me.uk
categories: [cli-utilities, version-control]

tags: [diff, tree-sitter, rust, git, structural]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Parses code with tree-sitter for over a hundred languages
  - Ignores formatting-only changes
  - Side-by-side output
  - Usable as Git's external diff tool
install: |
  brew install difftastic
---

Difftastic compares the structure of code, not just its lines. If you reformat a function or wrap an expression in parentheses, a line diff shows a mess, while Difftastic recognizes the content is the same and highlights only what really changed. It uses tree-sitter to parse many languages.

You can set it as Git's external diff tool and view the results next to your regular diff.

It can be slow on very large files, and its output is not a patch you can apply, so it complements rather than replaces standard diffs. It is excellent for code review after a large refactor or formatting change.
