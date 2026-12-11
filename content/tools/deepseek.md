---
name: DeepSeek
slug: deepseek
rank: 76
website: https://www.deepseek.com
description: Chinese AI lab whose open-weight reasoning and general models, including R1 and V3, reshaped expectations about cost and openness.
tool_type: ai
pricing: freemium
open_source: false
github: deepseek-ai/DeepSeek-V3
logo: https://github.com/deepseek-ai.png?size=96
docs_url: https://api-docs.deepseek.com
categories: [ai-models]

tags: [llm, deepseek, reasoning, open-weights, china, moe]
platforms: [web]
company: DeepSeek
features:
  - Open-weight mixture-of-experts models
  - R1 reasoning models published under a permissive license
  - Low-priced hosted API
  - Published technical reports with training details
---

DeepSeek surprised the industry in January 2025 when its R1 reasoning model matched leading closed systems at a fraction of the reported training cost, and the company released the weights under a permissive license. The V3 line of mixture-of-experts models followed a similar pattern, with detailed technical reports that other labs studied closely.

For developers, the appeal is price and openness. The hosted API is inexpensive, and the weights can be self-hosted if you have the hardware for them, or run in smaller distilled versions on a single machine.

Think about data handling before sending sensitive code to the hosted service, since it is operated from China, and review licenses per model. Many teams use the open weights through their own infrastructure or a third-party host instead.
