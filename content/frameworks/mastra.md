---
name: Mastra
slug: mastra
rank: 66
language: typescript
description: TypeScript framework for building AI agents and workflows, with memory, evals, and MCP support, from the team behind Gatsby.
logo: https://github.com/mastra-ai.png?size=96
website: https://mastra.ai
github: mastra-ai/mastra
year: 2024
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, agents, typescript, workflows, mcp, memory]
related_frameworks: [vercel-ai-sdk, langgraph, nextjs]
features:
  - "Agents with tools, memory, and structured output"
  - "Workflow engine with branching, suspend, and resume"
  - "Built-in evals and observability"
  - "MCP client and server support"
  - "Local dev playground and deployment to common hosts"
install:
  npm: "npm create mastra@latest"
---

Mastra is the answer to a question TypeScript developers kept asking: where is our LangGraph? It gives you agents, a workflow engine, memory, and evaluation in one package written for the Node and edge ecosystem. It was created by people who previously built Gatsby, and it builds on the Vercel AI SDK for model access.

The local playground lets you chat with an agent, inspect traces, and run workflows, which shortens the debug loop. Workflows support branching, parallel steps, and suspending for human input, and MCP servers can be both consumed and published.

It is younger than the Python options and moves quickly, so expect changes between versions. For full-stack JavaScript teams who want agents in the same language as their app, it is a leading pick.
