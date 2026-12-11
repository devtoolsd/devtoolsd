---
name: ESLint
slug: eslint
rank: 88
website: https://eslint.org
description: Pluggable linter that finds problems in JavaScript and TypeScript code and enforces consistent style and rules.
tool_type: build
pricing: free
open_source: true
license: MIT
github: eslint/eslint
logo: https://github.com/eslint.png?size=96
docs_url: https://eslint.org/docs/latest
categories: [code-quality]

tags: [javascript, typescript, linting, static-analysis, plugins]
platforms: [windows, macos, linux]
languages: [javascript]
language: javascript
features:
  - Configurable rules and shareable configs
  - Plugins for React, TypeScript, accessibility, and more
  - Automatic fixes for many rules
  - Flat config format as the default
install: |
  npm init @eslint/config@latest
---

ESLint catches bugs and enforces conventions before code runs: unused variables, missing dependencies in React hooks, accidental globals. Rules are plugins, so teams add typescript-eslint, React hooks checks, and accessibility rules and share configs across projects.

The flat config format introduced in recent versions replaced the old cascading `.eslintrc` files and simplified setup. Editors surface problems as you type, and many rules can fix themselves.

Linting large codebases can be slow, and configuration still trips people up. Biome and Oxlint are much faster for a subset of rules. ESLint's plugin ecosystem is the reason it stays the standard, especially for framework-specific checks.
