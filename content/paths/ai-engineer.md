---
name: AI Engineer
slug: ai-engineer
rank: 90
description: From Python fundamentals to building, evaluating, and shipping LLM applications and agents.
language: python
level: intermediate
duration: "~4 months"
tags: [ai, llm, agents, rag, python]
steps:
  - type: language
    slug: python
    note: Most AI tooling is Python first, so get comfortable with it, including async and typing.
  - type: course
    slug: zero-to-hero
    note: Build a GPT from scratch with Karpathy to understand what the models actually do.
  - type: book
    slug: ai-engineering
    note: Chip Huyen's guide to evaluation, prompting, retrieval, and production concerns.
  - type: tool
    slug: claude
    note: Learn one frontier model API well, including tool use, structured output, and caching.
  - type: tool
    slug: model-context-protocol
    note: The standard way to connect agents to tools and data.
  - type: framework
    slug: langgraph
    note: A graph-based framework for stateful agents with checkpoints and human approval.
  - type: tool
    slug: pgvector
    note: Retrieval without a new database, since vectors live next to your other data.
  - type: tool
    slug: langfuse
    note: Trace what your application really does before you try to improve it.
  - type: tool
    slug: promptfoo
    note: Write evals so changes to prompts and models do not silently break things.
  - type: resource
    slug: building-effective-agents
    note: Read this before adding more agents. Simple workflows often beat clever autonomy.
---

This path is for developers who can already code and want to build with language models. It starts with enough machine learning intuition to reason about model behavior, then moves quickly into the practical layer: APIs, tool use, retrieval, agent loops, and the observability and testing that make AI features dependable.

The recurring theme is measurement. Most failures in AI products come from not knowing whether a change helped, so tracing and evals appear early. Build a small project at every stage, such as a support bot over your own docs, instead of reading about it.

The tools change fast. Treat the specific libraries as examples of patterns, and expect to swap them as the field moves. The habits of writing evals, reading traces, and starting simple will outlast any framework.
