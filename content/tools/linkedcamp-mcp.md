---
name: LinkedCamp MCP
slug: linkedcamp-mcp
rank: 50
website: https://www.linkedcamp.com/mcp
description: Remote MCP server for LinkedCamp that lets AI assistants run LinkedIn and email outreach, including campaigns, the unified inbox, leads and analytics.
long_description: |
  LinkedCamp's hosted MCP server connects ChatGPT, Claude, Cursor and any Streamable HTTP MCP client to a LinkedCamp workspace. It exposes 133 tools for building LinkedIn and email campaigns, writing and editing sequences, managing leads, triaging the unified inbox and pulling reports. Requires a LinkedCamp plan with Pro features (Pro or Agency).

tool_type: api
pricing: paid
open_source: false
license: MIT

github: LinkedCamp/linkedcamp-mcp
logo: https://www.linkedcamp.com/mcp-icon-512.png
docs_url: https://docs.linkedcamp.com/mcp/overview

categories: [mcp]

tags: [mcp, linkedin, outreach, sales, remote]

features:
  - 133 tools across campaigns, sequences, leads, the unified inbox and analytics
  - Remote Streamable HTTP endpoint at https://mcp.linkedcamp.com/mcp
  - OAuth 2.1 with PKCE, or an API key
install: |
  # Add this remote server URL in your MCP client
  https://mcp.linkedcamp.com/mcp

company: LinkedCamp
featured: false
---

LinkedCamp MCP is the official hosted MCP server for LinkedCamp, a LinkedIn and email outreach tool. Clients connect to the remote endpoint over Streamable HTTP and authenticate with OAuth 2.1 + PKCE or an API key. The public repository holds the server's docs and manifests.
