---
name: Outreach2day MCP Server
slug: outreach2day-mcp
rank: 18
website: https://outreach2day.com/mcp
description: Remote MCP server for managing cold email domains, mailboxes and campaigns from an AI assistant.
tool_type: ai
pricing: paid
open_source: false
github: OutreachToday/mcp
logo: https://raw.githubusercontent.com/OutreachToday/mcp/main/assets/logo.png
docs_url: https://github.com/OutreachToday/mcp
categories: [mcp]
tags: [mcp, email, smtp, outreach]
features:
  - Domain availability checks and price quotes
  - Mailbox warmup status
  - Campaign drafts with email and LinkedIn steps
  - Preflight check before a campaign launch
  - Mailbox export to other sequencers
company: Outreach2day
---

Add `https://public.outreach2day.com/mcp` to an MCP client as a streamable HTTP server and sign in with OAuth in the browser. The tools `check_copy`, `check_domains`, `get_pricing` and `suggest_domains` answer without an account, so you can try the connection first. Everything else works on your own Outreach2day workspace. The server itself is hosted and closed source. The linked repository holds client configs and agent skills under the MIT license.

Pick it if you run outbound email and want to order domains, follow warmup or draft a campaign from Claude, Cursor or VS Code. Orders are quoted first and need your approval. It only manages Outreach2day mailboxes, which cost $2.50 a month each with a minimum of 12, and new mailboxes warm up for 14 days before they send. For transactional email such as receipts and password resets, use an email API instead.
