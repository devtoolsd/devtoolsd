---
name: SocialMediaScraper MCP (Python client)
slug: socialmediascraper-mcp
website: https://socialmediascraper.org/
description: MIT Python stdio MCP client with key-free offline request previews and separately paid, opt-in social-data execution.
long_description: |
  SocialMediaScraper MCP is an original MIT Python client adapter for developers connecting coding agents to public social-data research. It is separate from the proprietary hosted API and hosted MCP service. Its local list_operations, describe_operation and preview_request tools search a dated 197-operation catalog, inspect exact schemas and validate request plans without an API key or data request.

  The execute_request tool is disabled by default. Live data access requires the customer's own API key, prepaid balance, explicit local opt-in and confirmation of the exact request estimate/version. MIT covers the adapter code, not commercial API data access. There is no ongoing free data tier implied by the free client pricing label.

  Python 3.11+, Git and a compatible stdio MCP client are prerequisites. Source installation is documented below; no PyPI package is claimed. The source README links 20 original research Skills and guides for creator discovery, competitor comparison, comments, transcripts and campaign reports. Installing a Skill does not fetch data or create an automatic monitor.

  Output from preview_request is a plan containing method, URL/body and snapshot cost metadata, not a real social-data response. Unknown fields and invalid parameter types are rejected. Local process budget is not an account-wide billing cap and resets on restart; execution has no automatic retry, redirect following or pagination. A timeout can leave a live billable outcome uncertain. Check current provider docs and prices before independent execution.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: aistudio12/socialmediascraper-mcp
docs_url: https://github.com/aistudio12/socialmediascraper-mcp/blob/main/docs/getting-started.md
categories:
  - cli-tools
  - extensions
tags:
  - mcp
  - api-client
  - request-preview
  - social-data
platforms:
  - windows
  - macos
  - linux
languages:
  - python
language: python
features:
  - Offline discovery and exact input inspection across 197 dated API operations
  - Key-free request validation and URL/body previews
  - Default-disabled execution requiring explicit per-request paid confirmation
  - 20 original research Skills with individual installation and workflow guides
install: |
  # Python 3.11+ and Git; free MIT source client, not a PyPI package.
  python3 -m venv .venv
  .venv/bin/python -m pip install "git+https://github.com/aistudio12/socialmediascraper-mcp@0153137aaf8aec4643e99eba77934819e8bd2f6c"
  # Configure a compatible MCP client with the absolute .venv/bin/socialmediascraper-mcp path.
  # Keep SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS=false and SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD=0.
  # Windows uses .venv/Scripts/socialmediascraper-mcp.exe.
featured: false
---

Provider/AI-assisted contribution. This listing covers the MIT client; the paid API backend is not open source. Platform names describe the Python source-install route, not a claim that every desktop client UI was tested.

### First offline input

Call `list_operations` with `{"search":"profile","platform":"youtube","offset":0,"limit":10}`, then `describe_operation` with `{"operation_id":"youtube_profile"}`. For a synthetic identifier, call `preview_request` with:

```json
{"operation_id":"youtube_profile","parameters":{"channel_id":"UC_example_channel"},"idempotency_key":"youtube-preview-001"}
```

Inspect the returned method, URL/body and snapshot estimate. Do not call `execute_request` for this first exercise. This Python MCP result does not include a `request_sent` field; it differs from separate planner examples. `channelId` is an undeclared input and should be rejected instead of silently renamed.

See [official API docs](https://socialmediascraper.org/docs/), [current pricing](https://socialmediascraper.org/pricing/), [source verification revisions and limits](https://github.com/aistudio12/socialmediascraper-mcp/blob/main/docs/verification.md), and [all 20 guides](https://github.com/aistudio12/socialmediascraper-mcp/blob/main/docs/skills/index.md). Local process checks do not certify hosted OAuth, live data quality or account billing.
