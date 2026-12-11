---
name: Dify
slug: dify
rank: 60
website: https://dify.ai
description: Open-source platform for building LLM applications with a visual workflow editor, RAG pipelines, and agent features.
tool_type: platform
pricing: freemium
open_source: false
license: Dify Open Source License
github: langgenius/dify
logo: https://github.com/langgenius.png?size=96
docs_url: https://docs.dify.ai
categories: [ai-app-builders]

tags: [llm, workflows, rag, agents, low-code, self-hosted]
platforms: [web]
languages: [python, typescript]
language: python
features:
  - Visual workflow builder for LLM apps
  - Knowledge bases with document ingestion and retrieval
  - Agent mode with tool calling
  - API publishing and observability
  - Self-host with Docker Compose or use the cloud
install: |
  git clone https://github.com/langgenius/dify && cd dify/docker && docker compose up -d
---

Dify bundles what you need to ship a language-model app into one platform: a prompt editor, a visual workflow canvas, document ingestion for retrieval, agents with tools, and a way to publish the result as an API or a chat interface. It is aimed at teams where not everyone writes code.

It is easy to self-host with Docker Compose, which is a big part of its popularity, especially in companies that cannot use hosted services. A cloud edition is available as well.

The license is a modified Apache 2.0 with added conditions about multi-tenant services and branding, so read it before building a product on top. For internal tools and prototypes, Dify can save weeks.
