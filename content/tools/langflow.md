---
name: Langflow
slug: langflow
rank: 54
website: https://www.langflow.org
description: Visual builder for AI agents and RAG workflows with a Python backend, usable as an API server or MCP server.
tool_type: platform
pricing: freemium
open_source: true
license: MIT
github: langflow-ai/langflow
logo: https://github.com/langflow-ai.png?size=96
docs_url: https://docs.langflow.org
categories: [ai-app-builders]

tags: [llm, low-code, agents, rag, python, mcp]
platforms: [web]
languages: [python]
language: python
features:
  - Drag-and-drop editor with components you can edit in Python
  - Deploy flows as APIs or MCP servers
  - Playground for testing runs step by step
  - Integrations with many models and vector databases
install: |
  uv pip install langflow
---

Langflow pairs a visual editor with a Python codebase, so you can assemble a flow by dragging components and still open any component to change its code. That makes it more flexible than pure no-code tools for developers who want a fast start without losing control.

Finished flows can be exposed as REST endpoints or published as MCP servers, which lets other agents call them as tools. The playground shows each step as it runs.

It is MIT licensed and easy to run locally. Like other visual builders, complex flows can become tangled, so decide early whether the canvas is a prototype or your long-term source of truth.
