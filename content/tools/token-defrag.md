---
name: TokenDefrag
slug: token-defrag
website: https://github.com/yuseferi/token-defrag
description: Cut prompt tokens in long Claude Code and OpenCode sessions by shortening bulky tool output and old turns, with an opt-in live mode and offline savings estimates.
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
  - Opt-in live mode shortens bulky tool output before the model reads it in Claude Code and OpenCode, and condenses old Claude Code turns.
  - On the author's own 30-day history, estimated savings were 26% on sessions of 200+ calls and 9.9% overall.
  - In a hosted OpenCode test on a noisy failed build, live mode sent 28.4% fewer prompt tokens and the task still passed (one task, one pair of runs).
  - A paired mock eval for Claude Code sent 37.3% fewer prompt tokens with every task still passing.
  - Estimate potential savings offline from local session history.
  - Shadow mode measures live requests without rewriting them.
  - Savings on real sessions are estimates, not measured bills.
install: |
  brew install --cask yuseferi/tap/tokendefrag
  # or: go install github.com/yuseferi/token-defrag/cmd/tokendefrag@latest
---
