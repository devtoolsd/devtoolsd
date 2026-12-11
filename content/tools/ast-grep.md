---
name: ast-grep
slug: ast-grep
rank: 54
website: https://ast-grep.github.io
description: Fast tool for searching, linting, and rewriting code using its syntax tree, with patterns written like the code itself.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: ast-grep/ast-grep
logo: https://github.com/ast-grep.png?size=96
docs_url: https://ast-grep.github.io/guide/quick-start.html
categories: [cli-utilities, code-quality]

tags: [search, refactoring, tree-sitter, rust, linting]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Patterns that look like code, with $VAR wildcards
  - Rewrites matches across many files
  - Rules and tests for custom linters
  - Supports many languages through tree-sitter
install: |
  brew install ast-grep
---

ast-grep, run as `sg` or `ast-grep`, searches code by structure. A pattern like `console.log($ARG)` matches any call, however it is formatted, and `--rewrite` can turn each match into something else. That makes large mechanical refactors safer than regular expressions.

You can also write rules in YAML and use it as a custom linter in CI, and it integrates with editors and AI agents as a precise code search tool.

The pattern language takes some time to learn, and the rewrite is syntactic, so it does not understand types. For migrations such as deprecating an API across a big codebase, it is far more reliable than sed.
