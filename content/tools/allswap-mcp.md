---
name: AllSwap MCP
slug: allswap-mcp
rank: 40
website: https://allswap.io/swap
description: Read-only Model Context Protocol server over stdio for querying AllSwap supported crypto assets, official channels, and mainnet block-explorer URLs.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: allswapio/mcp-server
logo: https://github.com/allswapio.png?size=96
docs_url: https://allswap.io/docs/mcp
categories: [mcp]
tags: [mcp, crypto, blockchain, block-explorer, asset-catalog]
platforms: [macos, linux, windows]
company: AllSwap
languages: [javascript]
language: javascript
features:
  - List AllSwap public crypto asset catalog via read-only HTTPS GET
  - Return verified official website, docs, Chrome extension, and channel links
  - Build mainnet block-explorer URLs from transaction hashes offline
  - Zero API keys, zero wallet credentials, and zero runtime dependencies
install: |
  npx -y @allswapio/mcp-server
---

AllSwap MCP (`@allswapio/mcp-server`) is a lightweight, MIT-licensed Model Context Protocol server written in dependency-free Node.js (22+). It speaks JSON-RPC 2.0 over stdio and exposes three read-only tools for AI coding assistants and agents in Claude Desktop, Claude Code, Cursor, and VS Code: `list_supported_assets`, `get_official_channels`, and `get_tx_explorer_url`.

Because the server requires no API keys, wallet credentials, or runtime dependencies and carries strict `readOnlyHint: true` annotations, developers can verify official AllSwap channels, inspect supported cross-chain networks, and format explorer links safely without risking transaction execution or key exposure. Full client configuration snippets and OpenAPI documentation are linked above.
