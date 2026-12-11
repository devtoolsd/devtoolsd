---
name: Crush
slug: crush
rank: 70
website: https://charm.land/crush
description: Charm's terminal AI coding agent with a polished TUI, multi-model support, and LSP and MCP integration.
tool_type: ai
pricing: free
open_source: true
github: charmbracelet/crush
logo: https://github.com/charmbracelet.png?size=96
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, tui, go, charm, mcp]
platforms: [macos, linux, windows]
company: Charm
languages: [go]
language: go
features:
  - Bubble Tea terminal interface with session management
  - Switch models mid-session across many providers
  - LSP diagnostics and MCP servers as context
  - Per-tool permission prompts
  - Written in Go and distributed as a single binary
install: |
  brew install charmbracelet/tap/crush
---

Crush comes from Charm, the team that made Bubble Tea, Glow, and half of the terminal apps that look better than they need to. It is a coding agent that happens to be a very nice TUI, with session handling, a clean diff view, and quick model switching. If you care how your tools feel, this one stands out.

Its history is slightly tangled. It began life as the opencode-ai/opencode project by Kujtim Hoxha, which Charm took over and renamed Crush. The OpenCode you hear about today from the SST team is a separate project that picked up the name afterward.

Functionally it covers the usual ground: multiple providers, LSP feedback, MCP servers, and permission prompts. Check the repository for the current license terms before adopting it in a company, because they differ from the MIT and Apache projects around it.
