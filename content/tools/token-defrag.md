---
name: TokenDefrag
slug: token-defrag
website: https://github.com/yuseferi/token-defrag
description: Shorten bulky tool output and old turns in long Claude Code and OpenCode sessions with an opt-in live mode, and estimate potential savings offline.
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
  - Opt-in live mode shortens bulky tool output before the model reads it in Claude Code (beta) and OpenCode (experimental), and condenses old Claude Code turns.
  - Estimate potential savings offline from local session history.
  - Shadow mode measures live requests without rewriting them.
  - Savings are estimates, not measured bills; task quality is not yet verified.
install: |
  brew install --cask yuseferi/tap/tokendefrag
  # or: go install github.com/yuseferi/token-defrag/cmd/tokendefrag@latest
---
