---
name: OpenCode
slug: opencode
rank: 90
website: https://opencode.ai
description: Open-source, provider-agnostic AI coding agent with a polished terminal UI, plus desktop and IDE clients.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: anomalyco/opencode
docs_url: https://opencode.ai/docs
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, open-source, multi-provider, lsp, mcp]
platforms: [macos, linux, windows]
company: Anomaly
features:
  - Works with dozens of model providers, including local models
  - Separate build and plan agents with their own permissions
  - Client/server design, so the TUI, desktop app, and editors share one backend
  - Language server integration to feed diagnostics back to the model
  - Custom agents, commands, and MCP servers defined in config
  - Shareable session links
install: |
  curl -fsSL https://opencode.ai/install | bash
  # or
  npm install -g opencode-ai
---

OpenCode is the tool most people reach for when they want a Claude Code style experience without being tied to one vendor. You point it at Anthropic, OpenAI, Google, a local Ollama model, or an aggregator like OpenRouter, and the interface stays the same. It comes from the team behind SST and has grown into one of the most-starred projects in this category.

Under the hood it splits into a server and a client, which is why you can drive the same session from a terminal, a desktop window, or an editor extension. The default build and plan agents cover most work, and you can define your own with specific prompts, tools, and permissions. It also pulls in language server diagnostics, so the model sees type errors the way you would.

It is not the same project as the older OpenCode that Charm later renamed Crush, which causes some confusion in search results. If you care about owning your workflow and swapping models when pricing or quality shifts, this is a strong default.
