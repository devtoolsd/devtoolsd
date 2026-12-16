---
name: Zumpo
slug: zumpo
rank: 25
website: https://zumpo.io
description: Schedule social posts and track delivery to each connected account from a server-side API.
tool_type: api
pricing: freemium
open_source: false
docs_url: https://docs.zumpo.io
logo: https://zumpo.io/apple-icon.png
categories: [api-tools]
tags: [social-media, scheduling, webhooks, mcp]
platforms: [web]
languages: [typescript, python]
features:
  - Schedule a post for multiple destinations
  - Inspect delivery results for individual accounts
  - Verify incoming webhook signatures
install: |
  npm install @zumpo/sdk
---

A publishing dashboard can show a single scheduled post even when each social network reports a different result. The API lets your backend inspect each destination separately. If the original request times out, retry it with the same idempotency key.

This helps when you are building a shared publishing queue across networks. For a single account with a simple posting schedule, the network's own scheduler may be enough. The first two connected accounts carry no monthly fee. Live X publishing uses a separate prepaid balance.
