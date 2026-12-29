---
name: Verdictan
slug: verdictan
rank: 30
website: https://verdictan.com
description: Self-hosted AI gateway that applies request policies, routes model calls and tracks spending by team.
tool_type: ai
pricing: free
open_source: false
license: Source-available
logo: https://verdictan.com/brand/logo-256.png
docs_url: https://verdictan.com/docs/intro/
categories: [llm-platforms]
tags: [gateway, routing, budgets, policy]
platforms: [linux, macos]
languages: [typescript]
language: typescript
features:
  - Provider routing through one endpoint
  - Request redaction and blocking
  - Budget alerts and spending limits
  - Searchable decision records
---

Verdictan runs between an application and its model providers. Developers point an OpenAI-compatible client at the gateway and keep provider credentials out of the application.

Teams can test a YAML policy before they deploy it. A policy can redact sensitive data or block a request. The gateway records the decision so operators can inspect what happened to a particular call.
