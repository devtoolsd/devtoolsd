---
name: Agent Client Protocol
slug: agent-client-protocol
rank: 48
website: https://agentclientprotocol.com
description: Protocol that lets code editors talk to coding agents, started by Zed so any agent can plug into any compatible editor.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: agentclientprotocol/agent-client-protocol
logo: https://github.com/agentclientprotocol.png?size=96
categories: [ai-standards, editors-ides]

tags: [protocol, editors, agents, zed, acp]
platforms: [web]
features:
  - Standard messages between an editor and an agent subprocess
  - Lets one agent work in many editors
  - Supported in Zed, JetBrains IDEs, and others
  - Reference libraries in Rust and TypeScript
---

The Agent Client Protocol, or ACP, separates the editor from the agent. Zed started it so that Claude Code, Gemini CLI, Codex, and others could run inside the editor through one interface instead of each needing a custom plugin. The editor handles the user interface, and the agent runs as a subprocess speaking the protocol.

The benefit is choice. Editor authors implement ACP once and get access to many agents, and agent authors reach many editors without writing a plugin for each. Think of it as the language server idea applied to agents.

It is newer and less widely known than MCP, and support varies between editors. If you build an agent or an editor, it is worth following. If you just use tools, you will meet it only when a menu lists an agent you can add.
