---
name: Prettier
slug: prettier
rank: 88
website: https://prettier.io
description: Opinionated code formatter for JavaScript, TypeScript, CSS, Markdown, and more that ends style arguments.
tool_type: build
pricing: free
open_source: true
license: MIT
github: prettier/prettier
logo: https://github.com/prettier.png?size=96
docs_url: https://prettier.io/docs
categories: [code-quality]

tags: [formatter, javascript, typescript, css, markdown]
platforms: [windows, macos, linux]
languages: [javascript]
language: javascript
features:
  - Reformats code from the AST with consistent rules
  - Supports JavaScript, TypeScript, JSON, CSS, HTML, Markdown, and YAML
  - Few options by design
  - Editor integration and pre-commit support
install: |
  npm install --save-dev --save-exact prettier
---

Prettier prints your code the same way every time. It parses the file and re-emits it with its own rules for line width, quotes, and spacing, so style debates vanish from code review. You can run it on save in your editor or in a pre-commit hook.

It supports many languages beyond JavaScript, including CSS, Markdown, and YAML, which is handy for a single tool across a repo. The very small option list is a feature, and arguments about the remaining choices are rare.

Faster formatters such as Biome and Oxc offer near-compatible output at much higher speeds, which matters in very large repositories. For most teams Prettier remains the standard because everyone's editor already supports it.
