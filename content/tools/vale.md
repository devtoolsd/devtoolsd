---
name: Vale
slug: vale
rank: 30
website: https://vale.sh
description: Linter for prose that enforces a style guide on documentation, with rules for terminology, tone, and consistency.
tool_type: cli
pricing: freemium
open_source: true
license: MIT
github: vale-cli/vale
docs_url: https://vale.sh/docs
categories: [documentation, code-quality]
tags: [prose, linter, docs, style-guide, markdown]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Rules defined in YAML styles
  - Ready-made styles such as Google and Microsoft
  - Works with Markdown, reStructuredText, and HTML
  - Editor and CI integrations
install: |
  brew install vale
---

Vale checks writing like ESLint checks code. You configure a style, such as the Google developer documentation guide, and Vale flags passive voice, banned words, and inconsistent product names across your docs.

It is especially useful for large documentation sets with many contributors. Rules produce false positives, so tune them to your voice, and keep them in the repository so contributors can see why a check failed.
