---
name: Biome
slug: biome
rank: 72
website: https://biomejs.dev
description: Fast Rust-based toolchain that formats and lints JavaScript, TypeScript, JSON, and CSS in a single tool.
tool_type: build
pricing: free
open_source: true
license: MIT OR Apache-2.0
github: biomejs/biome
logo: https://github.com/biomejs.png?size=96
docs_url: https://biomejs.dev/guides/getting-started
categories: [code-quality]

tags: [rust, formatter, linter, javascript, typescript]
platforms: [windows, macos, linux]
languages: [rust]
language: rust
features:
  - Formatter that is mostly compatible with Prettier
  - Linter with hundreds of rules
  - One config file and one binary
  - Editor support through a language server
install: |
  npm install --save-dev --save-exact @biomejs/biome
---

Biome combines a formatter and a linter in one Rust binary that handles a whole repository in a blink. It grew from the Rome project, and its formatter matches Prettier's output closely, so switching causes few diffs. A single `biome.json` replaces several configuration files.

Speed is the main selling point, and it is noticeable in large monorepos and in editor feedback. Type-aware rules and a plugin system are catching up with what ESLint offers.

The rule ecosystem is smaller than ESLint's, so framework-specific checks may be missing. Many teams use Biome for formatting and basic linting, keeping ESLint only where they need a particular plugin.
