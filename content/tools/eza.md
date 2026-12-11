---
name: eza
slug: eza
rank: 62
website: https://eza.rocks
description: Modern replacement for ls with colors, icons, Git status, and tree view, a maintained fork of exa.
tool_type: cli
pricing: free
open_source: true
license: EUPL-1.2
github: eza-community/eza
logo: https://github.com/eza-community.png?size=96
docs_url: https://github.com/eza-community/eza#readme
categories: [cli-utilities]

tags: [ls, files, rust, git, tree]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Colored file types and optional icons
  - Git status column
  - Tree view with --tree
  - Human-readable sizes and sorting options
install: |
  brew install eza
---

eza lists directories with more information and better readability than plain `ls`. File types are colored, sizes are human-readable, and a column can show the Git status of each file. A tree view replaces the separate `tree` command.

It continues the work of exa, which was abandoned, and is maintained by a community team. Many developers alias `ls` to it.

The difference is cosmetic and convenient rather than essential. Remember that scripts should still call standard `ls`, since options and output differ and the alias is only for your interactive shell.
