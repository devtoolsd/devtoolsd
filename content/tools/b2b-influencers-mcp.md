---
name: B2B Influencers MCP Server
slug: b2b-influencers-mcp
rank: 20
website: https://b2binfluencer.marketing/
description: Read-only MCP server for looking up B2B creators, newsletters, podcasts and their sponsors.
tool_type: ai
pricing: free
open_source: false
logo: https://b2binfluencer.marketing/assets/icon.svg
docs_url: https://b2binfluencer.marketing/for-agents/
categories: [mcp]
tags: [mcp, podcasts, newsletters, research]
features:
  - Lookup by name, handle or URL
  - Creator search by topic and platform
  - Published sponsorship prices by format
---

Connect an MCP client to `https://b2binfluencer.marketing/mcp` over HTTPS. The server needs no API key. A search for `Acquired` with `lookup` returns both a podcast and a creator with the ID `acquired`. Keep the pair of fields `kind` and `id` when caching results. Pass `kind=podcast` and `id=acquired` to `get_publication` to fetch the show, including its guests and sponsors.

Use this server when an agent needs to check which shows have mentioned a brand before suggesting sponsors. A mention can come from an unpaid partnership. To calculate actual spend, you would need the contracts or invoices.
