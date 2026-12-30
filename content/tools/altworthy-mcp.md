---
name: Altworthy MCP
slug: altworthy-mcp
rank: 25
website: https://altworthy.com
description: Find alternatives to Big Tech apps and compare ownership, prices and licenses from an MCP client.
tool_type: ai
pricing: free
open_source: false
github: robertkeus/altworthy-mcp
logo: https://altworthy.com/icon-512.png
docs_url: https://altworthy.com/agents
categories: [mcp, search-engines]
tags: [mcp, software, alternatives, ownership, licensing]
platforms: [web]
company: Scheduled B.V.
features:
  - Find alternatives to an app by name
  - Compare up to four products
  - Trace ownership and price claims to dated sources
  - Suggest a correction after signing in with OAuth
install: |
  codex mcp add altworthy --url https://altworthy.com/mcp
---

Altworthy runs a hosted MCP server for researching software before a switch. Ask your assistant to find three alternatives to Gmail with a free plan, then check who owns each provider. The results link to dated sources so you can verify a claim before relying on it.

Use it to narrow down a shortlist. You still need to test whether a replacement works with your existing data and integrations. The ten lookup tools require no account or API key. The daily limit is 1,000 products per person or address.

Product submissions, corrections and status checks require OAuth. The GitHub repository contains connection examples and the registry manifest. The service runs on Altworthy’s infrastructure.
