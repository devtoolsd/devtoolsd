---
name: smolagents
slug: smolagents
rank: 50
language: python
description: Hugging Face's minimal agent library where the model writes its actions as Python code instead of JSON tool calls.
logo: https://github.com/huggingface.png?size=96
website: https://huggingface.co/docs/smolagents
github: huggingface/smolagents
year: 2024
pricing: free
open_source: true
license: Apache-2.0
tool_type: ai
tags: [ai, agents, huggingface, code-agents, python]
related_frameworks: [transformers, langgraph, pydantic-ai]
features:
  - "CodeAgent writes and runs Python as its action format"
  - "Sandboxed execution with E2B, Docker, and others"
  - "Works with Hugging Face, OpenAI, Anthropic, and local models"
  - "Tools from MCP servers and the Hub"
install:
  pip: "pip install smolagents"
---

smolagents is intentionally small, with the core logic fitting in roughly a thousand lines. Its main idea is that agents work better when they express actions as code. Instead of emitting a JSON tool call, the model writes a Python snippet that can call tools, loop, and combine results in a single step.

That tends to cut the number of model calls for tasks with several steps. Because generated code is risky to run, it supports sandboxes such as E2B and Docker.

It is a good teaching library and a decent way to experiment with open models, since the code is short enough to read in an evening. For production systems with strict reliability needs, a more structured framework may be the safer option.
