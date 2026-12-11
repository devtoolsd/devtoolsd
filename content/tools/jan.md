---
name: Jan
slug: jan
rank: 56
website: https://jan.ai
description: Open-source desktop app that runs language models offline and can also connect to cloud providers.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: janhq/jan
logo: https://github.com/janhq.png?size=96
docs_url: https://jan.ai/docs
categories: [llm-runtimes]

tags: [llm, local, desktop, offline, assistant]
platforms: [macos, linux, windows]
features:
  - Chat with local models fully offline
  - Connects to OpenAI-compatible and other cloud endpoints
  - Local API server
  - Extensions and assistants
install: |
  # download from jan.ai
---

Jan is an open-source chat app that treats your machine as the default home for models. You download weights from a built-in hub, chat with them without a network connection, and optionally switch to a hosted provider when you need a larger model. Conversations stay on your disk.

It also runs a local API server, so other tools can use the models you have loaded. The interface is simple and approachable, closer to a consumer chat client than to a developer console.

Jan occupies the same space as LM Studio, with the advantage that the code is open under Apache-2.0. If you care about auditing what your assistant does with your data, that matters. For heavy developer workflows, many people still pair it with Ollama or llama.cpp underneath.
