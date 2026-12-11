---
name: OpenAI Agents SDK
slug: openai-agents-sdk
rank: 78
language: python
description: Lightweight framework from OpenAI for multi-agent workflows with handoffs, guardrails, and tracing, available for Python and TypeScript.
logo: https://github.com/openai.png?size=96
website: https://openai.github.io/openai-agents-python
github: openai/openai-agents-python
year: 2025
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [ai, agents, openai, handoffs, guardrails, mcp]
related_frameworks: [claude-agent-sdk, langgraph, crewai, google-adk]
features:
  - "Agents, tools, and handoffs between agents"
  - "Input and output guardrails"
  - "Built-in tracing viewable in the OpenAI dashboard"
  - "MCP tool support and sessions for memory"
  - "Works with non-OpenAI models through adapters"
install:
  pip: "pip install openai-agents"
  npm: "npm install @openai/agents"
---

The OpenAI Agents SDK has a small surface on purpose. You create an agent with instructions and tools, optionally list other agents it can hand off to, and call a runner that loops until the job is done. The vocabulary fits in your head after one example, which sets it apart from heavier frameworks.

Guardrails validate inputs and outputs, tracing records every step, and sessions manage conversation memory. It supports hosted MCP tools and local MCP servers, and despite the name it can talk to other providers through adapters.

It grew out of the experimental Swarm project and replaced it. If you want the quickest path to a working multi-agent prototype, it is a strong choice. For heavy state management and long-running workflows, a graph-based tool like LangGraph gives you more control.
