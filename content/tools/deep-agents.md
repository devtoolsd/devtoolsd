---
name: Deep Agents
slug: deep-agents
rank: 56
website: https://github.com/langchain-ai/deepagents
description: LangChain's open-source, model-agnostic agent harness that borrows planning, subagent, and file-system patterns from Claude Code.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: langchain-ai/deepagents
logo: https://github.com/langchain-ai.png?size=96
docs_url: https://docs.langchain.com/oss/python/deepagents/overview
categories: [ai-coding-agents, agent-tools]

tags: [agent, harness, langgraph, planning, subagents, python]
platforms: [macos, linux, windows]
company: LangChain
languages: [python]
language: python
features:
  - Built-in planning tool and virtual file system
  - Subagents with isolated context
  - Runs on LangGraph, so state and streaming come along
  - Works with any LangChain-supported model
  - CLI that gives a coding-agent experience
install: |
  pip install deepagents
---

Deep Agents packages the lessons from tools like Claude Code and Manus into a library. It gives an agent a to-do list for planning, a file system to offload context, and the ability to spawn subagents for subtasks, then lets you swap in any model that LangChain supports. The aim is a "batteries-included" harness rather than a bare loop.

Since it sits on LangGraph, you inherit streaming, checkpoints, and human-in-the-loop controls, and a CLI offers a ready-made terminal agent. It is a good starting point for building a custom agent without reimplementing the patterns that make long tasks work.

It is newer than the frameworks it builds on, and the line between harness and framework is blurry. If you want an off-the-shelf tool, OpenCode or Claude Code are further along. If you are building your own agent in Python, this is the quickest scaffold.
