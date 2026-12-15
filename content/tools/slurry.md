---
name: Slurry
slug: slurry
rank: 30
website: https://slurry.io
description: Simulated vendor APIs that share one made-up company, for testing AI agents and integrations before they touch real systems.
tool_type: testing
pricing: paid
open_source: false
docs_url: https://slurry.io/docs
categories: [api-tools]
tags: [api, testing, mcp, ai-agents, test-data]
platforms: [web]
features:
  - Stateful simulations of vendor APIs such as Stripe, HubSpot, Jira, Salesforce and Gmail
  - The same made-up people and companies in every simulation
  - Failures on purpose, such as errors, delays, rate limits and broken replies
  - Checks on a run, from the request log and the records it left
  - A hosted MCP server, a REST API and a command line tool
company: Slurry
featured: false
---

Slurry hosts pretend versions of vendor APIs, filled with the records of one made-up company. You point your code or agent at a simulation by changing the base address and key, and what it writes is there on the next call.

You can make calls fail on purpose, then grade the run: which calls were made, in what order, and what the records say afterwards.

It is a hosted, paid service with a 7-day trial that needs a card. It covers HTTP APIs only and does not copy the vendors' screens. If you want a free tool that runs on your own machine, or you are mocking your own API, an open source mock server is a better fit.
