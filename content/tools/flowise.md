---
name: Flowise
slug: flowise
rank: 50
website: https://flowiseai.com
description: Drag-and-drop builder for LLM chains and agents, built on LangChain and LlamaIndex components.
tool_type: platform
pricing: freemium
open_source: true
license: Apache-2.0
github: FlowiseAI/Flowise
logo: https://github.com/FlowiseAI.png?size=96
docs_url: https://docs.flowiseai.com
categories: [ai-app-builders]

tags: [llm, low-code, langchain, agents, rag, node]
platforms: [web]
languages: [typescript]
language: typescript
features:
  - Visual canvas for chaining models, tools, and retrievers
  - Chatflows and multi-agent flows
  - API and embeddable chat widget for each flow
  - Self-host with npm or Docker
install: |
  npx flowise start
---

Flowise gives you a canvas where you drop LangChain-style components and wire them together: a model, a prompt, a vector store, a tool. Each flow becomes an API endpoint or an embeddable chat widget, so you can prototype a retrieval bot in an afternoon.

It is written in TypeScript, runs with a single npm command or Docker, and is licensed under Apache-2.0, which keeps it easy to adopt.

Visual builders hit limits when logic gets complex, and debugging a large canvas is harder than reading code. Many teams use Flowise to prototype, then rewrite the flow in code with LangGraph or similar when it needs to be maintained.
