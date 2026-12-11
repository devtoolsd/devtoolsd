---
name: Letta
slug: letta
rank: 54
website: https://www.letta.com
description: Platform for building stateful agents with long-term memory, formerly known as MemGPT, with an open-source server and developer tools.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: letta-ai/letta
logo: https://github.com/letta-ai.png?size=96
docs_url: https://docs.letta.com
categories: [agent-tools]
tags: [memory, agents, stateful, memgpt, python]
platforms: [web, linux, macos]
languages: [python]
language: python
features:
  - Agents that manage their own memory blocks and archives
  - Persistent state stored on a server, not in a chat window
  - REST API and SDKs for Python and TypeScript
  - Agent development environment for inspecting memory
install: |
  pip install letta-client
---

Letta grew out of the MemGPT research project, which proposed treating an LLM's context window like an operating system's memory, paging information in and out. The platform packages that idea: agents keep core memory in context, archive older material to storage, and edit their own memory with tools.

Agents live on a server and keep their identity between runs, which suits long-lived assistants and companions. The design is opinionated, so check whether its memory model matches your use case before building on it.
