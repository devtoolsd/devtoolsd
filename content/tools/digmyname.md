---
name: DigMyName
slug: digmyname
rank: 20
website: https://digmyname.com
description: Free domain search that checks 50+ extensions and compares registration, renewal, and transfer prices at 6 registrars, with a JSON API and an MCP server.
tool_type: api
pricing: free
open_source: false
docs_url: https://digmyname.com/api
logo: https://digmyname.com/favicon.svg
categories: [api-tools, mcp]

tags: [domains, rdap, whois, registrar-prices, mcp]
platforms: [web]
company: DigMyName
features:
  - Availability check across 50+ extensions
  - Registration, renewal, and transfer prices at 6 registrars
  - Unverified state when the sources disagree
  - JSON API without a key or an account
  - MCP server with four tools for AI agents
install: |
  # MCP server
  npx -y domain-check-skills-mcp
---

DigMyName is a domain search for the moment when you have a project name and need to know where it is still free. You type one name and get a list of extensions with the first-year price next to the renewal price. Availability comes from registry RDAP data and DNS, with a third source for unclear cases. If the sources disagree, the result says Unverified. The first answer arrives in under 0.5 s at the 95th percentile for a cold visitor, measured in September 2026.

Developers can call the same checks through a JSON API that needs no key, limited to 60 requests per minute per IP. The MCP server exposes them to Claude, Cursor, and other clients over stdio. The MCP package is MIT licensed, while the website itself is not open source.

Pick it when you want renewal costs in view before you buy, or when an agent should check names for you. It is not a registrar, so you still buy the domain elsewhere, and it is not the right choice for bulk monitoring or for extensions outside its list.
