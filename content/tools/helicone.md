---
name: Helicone
slug: helicone
rank: 42
website: https://www.helicone.ai
description: Open-source LLM observability platform that logs requests through a proxy or SDK and tracks cost, latency, and errors.
tool_type: monitoring
pricing: freemium
open_source: true
license: Apache-2.0
github: Helicone/helicone
logo: https://github.com/Helicone.png?size=96
docs_url: https://docs.helicone.ai
categories: [llm-observability, llm-platforms]

tags: [llm, observability, proxy, cost-tracking, caching]
platforms: [web]
languages: [typescript]
language: typescript
features:
  - One-line integration by changing the base URL
  - Request logging, sessions, and user-level analytics
  - Caching, rate limiting, and prompt versioning
  - Self-hostable
---

Helicone sits in front of your model provider as a proxy. Change the base URL and add a header, and every request is logged with its cost, latency, and token counts. There is no heavy SDK to adopt, which is why it is easy to try in an afternoon.

The dashboard shows spend by user and by feature, lets you group requests into sessions, and supports caching and rate limits at the gateway.

A proxy adds a network hop and another dependency in your request path, so evaluate that against SDK-based tools like Langfuse. It is a nice fit for small teams who mostly want visibility into cost and usage without restructuring their code.
