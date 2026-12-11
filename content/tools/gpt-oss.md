---
name: gpt-oss
slug: gpt-oss
rank: 60
website: https://openai.com/index/introducing-gpt-oss
description: OpenAI's open-weight reasoning models, released under Apache-2.0 in two sizes for local and self-hosted use.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: openai/gpt-oss
logo: https://github.com/openai.png?size=96
categories: [ai-models]

tags: [llm, openai, open-weights, reasoning, local]
platforms: [web]
company: OpenAI
features:
  - 20B and 120B parameter mixture-of-experts models
  - Configurable reasoning effort
  - Tool use and structured output support
  - Apache-2.0 license
install: |
  ollama run gpt-oss:20b
---

gpt-oss marked OpenAI's return to open weights, its first since GPT-2. Released in August 2025, it comes in a 20B version that fits on a high-end consumer machine and a 120B version for a single large GPU. Both are mixture-of-experts reasoning models, and you can adjust how much thinking they do per request.

Because the license is Apache-2.0, companies can use, modify, and ship the models without negotiating terms. The models support function calling and structured output, which makes them useful as the engine of a self-hosted agent.

They are not the strongest models available, and they lag OpenAI's own hosted systems. Their value is control: your data never leaves your infrastructure, and you can fine-tune them. Ollama, vLLM, and LM Studio all run them.
