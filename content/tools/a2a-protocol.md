---
name: Agent2Agent Protocol
slug: a2a-protocol
rank: 56
website: https://a2a-protocol.org
description: Open protocol for communication between independent AI agents, contributed by Google to the Linux Foundation.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: a2aproject/A2A
logo: https://github.com/a2aproject.png?size=96
docs_url: https://a2a-protocol.org/latest
categories: [ai-standards, mcp]

tags: [protocol, agents, interoperability, google, linux-foundation]
platforms: [web]
company: Linux Foundation
features:
  - Agent cards describe what an agent can do
  - Task lifecycle with streaming updates
  - Works over HTTP with JSON-RPC and gRPC
  - SDKs for Python, JavaScript, Java, Go, and .NET
---

A2A, short for Agent2Agent, aims at a different problem than MCP. Where MCP connects an agent to tools, A2A lets one agent discover and delegate work to another agent that may be built by a different team, framework, or vendor. Each agent publishes a card describing its skills, and tasks move through a defined lifecycle with streaming updates.

Google introduced it in 2025 and donated it to the Linux Foundation. Several enterprise vendors back it, and you will find it in Google's agent tooling and some cloud platforms.

Adoption has been slower and quieter than MCP, partly because most people still run a single agent talking to tools rather than fleets of agents negotiating with each other. If you build multi-agent systems across organizations, it is worth knowing. Otherwise it is a standard to watch.
