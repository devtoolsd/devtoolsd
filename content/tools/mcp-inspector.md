---
name: MCP Inspector
slug: mcp-inspector
rank: 44
website: https://modelcontextprotocol.io/docs/tools/inspector
description: Visual debugging tool for testing and inspecting MCP servers without needing a full AI client.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: modelcontextprotocol/inspector
logo: https://github.com/modelcontextprotocol.png?size=96
categories: [mcp, testing]

tags: [mcp, debugging, testing, developer-tools]
platforms: [macos, linux, windows]
languages: [typescript]
language: typescript
features:
  - Browser UI for calling tools and reading resources
  - Shows raw requests and responses
  - Supports stdio and HTTP transports
  - CLI mode for scripting
install: |
  npx @modelcontextprotocol/inspector
---

The MCP Inspector is the first tool to reach for when you are writing an MCP server. You start your server through it, then call tools, browse resources, and watch the raw JSON messages in a browser interface. It saves you from guessing whether a bug lives in your server or in the client you are testing with.

It supports both local stdio servers and remote HTTP ones, and a CLI mode lets you script checks in CI. Because the Inspector shows exactly what the protocol carries, it is also good for learning how MCP works.

It is a developer tool, not something end users need. If you only consume servers, you can skip it, but anyone building one will use it constantly.
