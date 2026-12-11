---
name: Model Context Protocol
slug: model-context-protocol
rank: 94
website: https://modelcontextprotocol.io
description: Open standard for connecting AI applications to tools and data sources, now governed by the Linux Foundation's Agentic AI Foundation.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: modelcontextprotocol/modelcontextprotocol
logo: https://github.com/modelcontextprotocol.png?size=96
docs_url: https://modelcontextprotocol.io/docs/getting-started/intro
categories: [mcp, ai-standards]

tags: [protocol, mcp, tools, anthropic, standard, json-rpc]
platforms: [macos, linux, windows, web]
company: Agentic AI Foundation
features:
  - Servers expose tools, resources, and prompts over a common protocol
  - Clients in IDEs, chat apps, and agent frameworks
  - Local stdio and remote HTTP transports
  - Official SDKs for TypeScript, Python, Java, Kotlin, C#, Go, and more
---

The Model Context Protocol, or MCP, is a standard way for an AI application to talk to the outside world. Anthropic introduced it in late 2024. Instead of every assistant writing a custom integration for GitHub, Postgres, Slack, or a browser, a server implements the protocol once and any compatible client can use it. People often describe it as USB-C for tools, which is a bit cute but mostly accurate.

It spread unusually fast. OpenAI, Google, Microsoft, and nearly every coding agent on this page added support, and thousands of servers now exist for everything from databases to design tools. In December 2025 it moved to the Agentic AI Foundation, a Linux Foundation project, so no single company owns it.

The ecosystem is uneven. Many community servers are quick wrappers with little security thought, and giving an agent broad tool access has real risks. Read what a server can do before connecting it, and prefer official or well-maintained ones.
