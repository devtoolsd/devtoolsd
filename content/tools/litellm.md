---
name: LiteLLM
slug: litellm
rank: 72
website: https://www.litellm.ai
description: Python SDK and proxy server that calls more than a hundred LLM providers through one OpenAI-style interface.
tool_type: ai
pricing: freemium
open_source: true
license: MIT
github: BerriAI/litellm
logo: https://github.com/BerriAI.png?size=96
docs_url: https://docs.litellm.ai
categories: [llm-platforms]

tags: [llm, gateway, proxy, openai-compatible, routing, python]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Unified completion API across many providers
  - Proxy server with virtual keys, budgets, and rate limits
  - Retries, fallbacks, and load balancing between deployments
  - Spend tracking and logging callbacks
install: |
  pip install litellm
---

LiteLLM exists because every model provider has a slightly different API. It translates calls into the OpenAI format and back, so switching from one vendor to another is a one-line change. It works as a Python library or as a proxy server that your whole company can point at.

The proxy is where it earns money for teams. You can issue virtual API keys, set per-team budgets, route requests across providers, retry on failure, and log spend. That turns a pile of vendor accounts into one managed endpoint.

It is open source under MIT, with enterprise features behind a license. Quality across providers varies, and some provider-specific features do not map neatly. For a platform team centralizing LLM access, it is a common starting point.
