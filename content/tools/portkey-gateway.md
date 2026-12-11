---
name: Portkey AI Gateway
slug: portkey-gateway
rank: 38
website: https://portkey.ai
description: Open-source gateway that routes requests to more than a thousand models with fallbacks, retries, caching, and guardrails.
tool_type: ai
pricing: freemium
open_source: true
license: MIT
github: Portkey-AI/gateway
logo: https://github.com/Portkey-AI.png?size=96
docs_url: https://portkey.ai/docs
categories: [llm-platforms]
tags: [gateway, routing, fallbacks, caching, guardrails]
platforms: [web, linux]
company: Portkey
languages: [typescript]
language: typescript
features:
  - One API for many providers
  - Automatic retries, fallbacks, and load balancing
  - Semantic and simple caching
  - Guardrails and a hosted control plane
install: |
  npx @portkey-ai/gateway
---

A gateway sits between your app and the model providers and takes care of the boring reliability work: retry on a 429, fail over to a second provider, cache identical requests. Portkey's gateway is small and runs as a Node process or edge function.

It covers similar ground to LiteLLM, with a managed dashboard on top for teams that want logs and budgets. Choose based on which ecosystem and hosting model suit you.
