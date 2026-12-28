---
name: TokenDefrag
slug: token-defrag
website: https://github.com/yuseferi/token-defrag
description: Make returning to long Claude Code sessions cost less. Summarizes older turns once the prompt cache has expired and keeps recent work word for word.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: yuseferi/token-defrag
docs_url: https://github.com/yuseferi/token-defrag#quick-start
categories:
  - cli-tools
tags:
  - coding-agents
  - token-usage
  - cost-estimation
platforms:
  - macos
  - linux
languages:
  - go
language: go
features:
  - Waits for the prompt cache to expire, then replaces older Claude Code turns with a summary made locally, without an extra model call.
  - In a 7-step Claude Code test with two breaks, cost was 33.6% lower on Opus 5.6 (one run) and all code checks passed.
  - Without breaks, expect little or no saving.
  - Also shortens bulky tool output in Claude Code and OpenCode.
  - Estimate potential savings offline from local session history.
  - Live rewriting is experimental and off until you turn it on.
install: |
  brew install --cask yuseferi/tap/tokendefrag
  # or: go install github.com/yuseferi/token-defrag/cmd/tokendefrag@latest
---
