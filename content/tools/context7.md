---
name: Context7
slug: context7
rank: 66
website: https://context7.com
description: MCP server and service that feeds up-to-date, version-specific library documentation to coding agents.
tool_type: ai
pricing: freemium
open_source: true
license: MIT
github: upstash/context7
logo: https://github.com/upstash.png?size=96
categories: [mcp, documentation]

tags: [mcp, docs, libraries, context, upstash]
platforms: [macos, linux, windows]
company: Upstash
languages: [typescript]
language: typescript
features:
  - Resolves a library name to current documentation
  - Injects only the relevant snippets into the prompt
  - Works with Cursor, Claude Code, VS Code, and other MCP clients
  - Add "use context7" to a prompt to trigger it
install: |
  npx -y @upstash/context7-mcp
---

Models learn libraries as they existed at training time, which is why they sometimes call functions that were renamed two versions ago. Context7 addresses that by fetching current documentation for a library and putting the relevant snippets in front of the model right when you ask.

You install it as an MCP server in your agent, then mention it in a prompt or add a rule to use it automatically. It indexes thousands of libraries, and you can also request a specific version.

It does not fix every hallucination, and the quality depends on how good the source documentation is. Still, for fast-moving frameworks it often saves a round of debugging with a confidently wrong API.
