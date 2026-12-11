---
name: OpenAI GPT Models
slug: openai-models
rank: 96
website: https://platform.openai.com
description: OpenAI's GPT and reasoning models, delivered through the API, ChatGPT, and tools like Codex.
tool_type: ai
pricing: freemium
open_source: false
docs_url: https://platform.openai.com/docs
categories: [ai-models]

tags: [llm, openai, gpt, api, reasoning, multimodal]
platforms: [web, macos, windows]
company: OpenAI
features:
  - Responses API with built-in tools for web search and file search
  - Reasoning models that spend extra compute on hard problems
  - Image, audio, and vision input and output
  - Codex for agentic software work
  - Open-weight gpt-oss models for local use
---

OpenAI's models introduced most people to this technology, and they remain the most widely used through ChatGPT and the API. For developers, the current center of gravity is the Responses API, which combines text generation, tool calling, and built-in capabilities such as web search and file search in one interface. Reasoning models handle harder multi-step problems at higher latency and cost.

The ecosystem around them is broad. Codex covers coding agents in the terminal, IDE, and cloud, the Agents SDK handles orchestration, and Azure offers many of the same models for enterprises. In 2025 OpenAI also released open-weight models, giving a path to local use.

Model names, prices, and limits change often, and older versions get retired on a schedule. Pin versions in production, check the deprecation page regularly, and run your own evaluations when upgrading instead of assuming the newest model is better for your task.
