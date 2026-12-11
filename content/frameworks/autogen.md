---
name: AutoGen
slug: autogen
rank: 52
language: python
description: Microsoft Research's multi-agent conversation framework, now in maintenance mode as Microsoft moves to its Agent Framework.
logo: https://github.com/microsoft.png?size=96
website: https://microsoft.github.io/autogen
github: microsoft/autogen
year: 2023
pricing: free
open_source: true
license: MIT
tool_type: ai
tags: [ai, agents, multi-agent, microsoft, python, research]
related_frameworks: [ag2, microsoft-agent-framework, crewai, semantic-kernel]
features:
  - "Conversable agents that exchange messages"
  - "AgentChat API for common multi-agent patterns"
  - "AutoGen Studio for a low-code interface"
  - "Cross-language support for Python and .NET"
install:
  pip: "pip install autogen-agentchat autogen-ext[openai]"
---

AutoGen was the framework that made multi-agent conversation a popular idea. Agents are objects that send messages to each other, and you compose them into group chats where a planner, a coder, and a critic can work through a task. It came from Microsoft Research and was influential in how people think about agent collaboration.

In late 2025 Microsoft announced the Microsoft Agent Framework, which merges ideas from AutoGen and Semantic Kernel, and the older project moved to maintenance. Part of the original community also continues the earlier codebase as AG2.

You will still see AutoGen in tutorials and research code. For new projects inside the Microsoft ecosystem, look at the Agent Framework first. The concepts transfer, so learning AutoGen is not wasted time.
