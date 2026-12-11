---
name: OpenRouter
slug: openrouter
rank: 76
website: https://openrouter.ai
description: One API and one bill for hundreds of models from many providers, with routing and fallbacks built in.
tool_type: ai
pricing: paid
open_source: false
docs_url: https://openrouter.ai/docs
categories: [llm-platforms]

tags: [llm, api, gateway, routing, models, pricing]
platforms: [web]
features:
  - Single OpenAI-compatible endpoint for many providers
  - Unified billing and prepaid credits
  - Provider routing and automatic fallbacks
  - Model catalog with pricing and context sizes
  - Supports bring-your-own-key
---

OpenRouter is a marketplace and gateway for language models. You get one API key and one balance, and you can call models from Anthropic, OpenAI, Google, Meta, Mistral, and many smaller hosts by changing the model string. The catalog lists price and context length per model, which makes comparison easy.

Developers like it for trying a new model on launch day without opening yet another account. It also routes around outages by falling back to other providers hosting the same model.

You pay a small markup over provider prices, and your prompts pass through a third party, which may matter for sensitive work. Many coding agents, including OpenCode, Cline, and Kilo Code, support it directly, so it is one of the simplest ways to get broad model access.
