---
name: Cognee
slug: cognee
rank: 38
website: https://www.cognee.ai
description: Open-source memory engine that turns documents and conversations into a knowledge graph and vector index for agents to query.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: topoteretes/cognee
logo: https://github.com/topoteretes.png?size=96
docs_url: https://docs.cognee.ai
categories: [agent-tools]
tags: [memory, knowledge-graph, rag, agents, python]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Builds a knowledge graph from your data with an LLM
  - Combines graph and vector search for retrieval
  - Runs locally with common graph and vector databases
  - Python API with a few core calls
install: |
  pip install cognee
---

Cognee tackles the question of how an agent should remember relationships, not just similar text. It ingests documents, extracts entities and links between them, and stores the result in a graph alongside embeddings, so retrieval can follow connections instead of only matching words.

It can run fully on your own machine, which appeals to privacy-minded teams. Graph construction costs model calls and can create noise, so evaluate retrieval quality on your own data before trusting it.
