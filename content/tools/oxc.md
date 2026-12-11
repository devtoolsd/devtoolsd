---
name: Oxc
slug: oxc
rank: 54
website: https://oxc.rs
description: Collection of high-performance JavaScript tools written in Rust, including a parser, linter called Oxlint, formatter, and transformer.
tool_type: build
pricing: free
open_source: true
license: MIT
github: oxc-project/oxc
logo: https://github.com/oxc-project.png?size=96
docs_url: https://oxc.rs
categories: [code-quality]

tags: [rust, parser, linter, oxlint, voidzero]
platforms: [windows, macos, linux]
company: VoidZero
languages: [rust]
language: rust
features:
  - Very fast parser and AST used by other tools
  - Oxlint with hundreds of ESLint-style rules
  - Transformer, resolver, and minifier components
  - Foundation for Rolldown
install: |
  npx oxlint@latest
---

Oxc, the JavaScript Oxidation Compiler, is a set of Rust libraries for working with JavaScript and TypeScript. Its parser is among the fastest available, and other tools build on it, including Rolldown. The best-known command-line piece is Oxlint, which runs ESLint-compatible rules across a codebase in milliseconds.

VoidZero, which also develops Vite, funds the project. Oxlint can run alongside ESLint, taking over the cheap rules and leaving the plugin-heavy ones to the older tool.

Coverage of framework plugins and type-aware rules is still growing. Try Oxlint as a fast first pass in CI. If you work on a very large repository, the time savings are substantial.
