---
name: Lefthook
slug: lefthook
rank: 40
website: https://lefthook.dev
description: Fast Git hooks manager written in Go that runs commands in parallel, works in any language, and needs no runtime.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: evilmartians/lefthook
logo: https://github.com/evilmartians.png?size=96
docs_url: https://lefthook.dev
categories: [version-control, code-quality]

tags: [git-hooks, go, parallel, monorepo]
platforms: [macos, linux, windows]
company: Evil Martians
languages: [go]
language: go
features:
  - One lefthook.yml describes all hooks
  - Parallel execution and file globbing
  - Works in monorepos
  - Single binary with npm, Ruby, and Python wrappers
install: |
  brew install lefthook
---

Lefthook is a Git hooks manager that ships as a single Go binary. You describe commands in `lefthook.yml`, give each a glob so it runs only on relevant files, and mark them parallel, and hooks that took ten seconds drop to two. It has no dependency on Node, Ruby, or Python.

It is a good fit for monorepos where different packages need different checks, and for teams who find pre-commit's isolated environments heavy.

The tradeoff is that you manage tool installation yourself, because Lefthook only runs commands. Your formatters and linters must already be available on every machine. It is a nice choice for JavaScript teams who want something faster than Husky with lint-staged.
