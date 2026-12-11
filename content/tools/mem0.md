---
name: Mem0
slug: mem0
rank: 62
website: https://mem0.ai
description: Memory layer for AI agents that extracts, stores, and retrieves facts about users and sessions so assistants remember across conversations.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: mem0ai/mem0
logo: https://github.com/mem0ai.png?size=96
docs_url: https://docs.mem0.ai
categories: [agent-tools]
tags: [memory, agents, personalization, vector-store, python]
platforms: [web, linux, macos, windows]
languages: [python]
language: python
features:
  - Extracts memories from conversations and updates them over time
  - Search across user, session, and agent memory
  - Python and JavaScript SDKs plus a hosted platform
  - Works with common vector stores and model providers
install: |
  pip install mem0ai
---

Language models forget everything between sessions unless you give them something to read. Mem0 sits beside your agent, pulls out durable facts such as preferences and past decisions, and returns the relevant ones the next time the user shows up. That turns a generic assistant into one that knows who it is talking to.

You can run the open-source library with your own vector store or use the hosted service. Memory is easy to get wrong, because stale or incorrect facts can poison later answers, so plan for review and deletion, and treat stored memories as personal data.
