---
name: Groq
slug: groq
rank: 52
website: https://groq.com
description: Inference provider built on custom LPU chips, known for very fast token generation on open models through GroqCloud.
tool_type: ai
pricing: freemium
open_source: false
docs_url: https://console.groq.com/docs
categories: [llm-platforms]
tags: [inference, lpu, fast, api, open-models]
platforms: [web]
company: Groq
features:
  - Extremely fast output on supported open models
  - OpenAI-compatible API
  - Free tier with rate limits
  - Speech-to-text and tool-calling support
---

Groq designed its own chip, the language processing unit, to generate tokens quickly, and GroqCloud exposes it through an API. For interactive experiences such as voice assistants and live coding help, the low latency is noticeable.

The model selection is smaller than at general-purpose hosts, and rate limits on the free tier can be tight. It is worth testing when speed matters more than having every model available. Do not confuse it with Elon Musk's similarly named Grok.
