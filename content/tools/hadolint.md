---
name: Hadolint
slug: hadolint
rank: 44
website: https://github.com/hadolint/hadolint
description: Dockerfile linter that parses your file into an AST and applies best-practice rules, with ShellCheck integration for RUN commands.
tool_type: devops
pricing: free
open_source: true
license: GPL-3.0
github: hadolint/hadolint
logo: https://github.com/hadolint.png?size=96
docs_url: https://github.com/hadolint/hadolint#readme
categories: [containers, code-quality]
tags: [docker, dockerfile, linter, haskell, best-practices]
platforms: [linux, macos, windows]
languages: [haskell]
language: haskell
features:
  - Rules for pinned versions, layers, and user settings
  - Embeds ShellCheck to lint shell inside RUN
  - Configurable ignores
  - Docker image and CI integrations
install: |
  brew install hadolint
---

Hadolint reads a Dockerfile and warns about practices that lead to larger or less secure images: unpinned package versions, missing `--no-install-recommends`, running as root. It also lints the shell inside RUN steps.

It is small and fast, ideal for a pre-commit hook or a CI step. Combine it with image scanners to cover the built result.
