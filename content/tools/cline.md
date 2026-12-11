---
name: Cline
slug: cline
rank: 80
website: https://cline.bot
description: Open-source coding agent for VS Code that asks for approval at each step, with bring-your-own-model flexibility.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: cline/cline
logo: https://github.com/cline.png?size=96
docs_url: https://docs.cline.bot
categories: [ai-coding-agents, editors-ides]

tags: [agent, vscode, human-in-the-loop, mcp, byok]
platforms: [macos, linux, windows]
features:
  - Plan and Act modes, with approval before each file edit or command
  - Bring your own API key for Anthropic, OpenAI, Google, OpenRouter, or local models
  - Browser control for testing the app it just built
  - MCP server marketplace and custom tool creation
  - Workspace checkpoints to compare or roll back
install: |
  # VS Code: search for "Cline" in the Extensions view
---

Cline brought the agent loop into the editor in a way developers could trust. Every file change and every shell command shows up as a diff or a prompt that you approve, which is slower than letting an agent run free but much easier to reason about. It runs in VS Code, with a CLI and other editor integrations following later.

You bring your own model key, so cost is whatever your provider charges, and you can point it at local models if you prefer. Checkpoints let you compare the workspace at each step, and the MCP marketplace makes it simple to add tools like databases or issue trackers.

Cline also spawned a family of forks, Roo Code and Kilo Code among them, which tells you something about how much people liked the design. If you want an agent inside VS Code with explicit control, it is one of the best places to start.
