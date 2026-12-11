---
name: Arize Phoenix
slug: arize-phoenix
rank: 48
website: https://arize.com/phoenix
description: Open-source tool for tracing and evaluating LLM applications, built on OpenTelemetry and runnable in a notebook or container.
tool_type: monitoring
pricing: freemium
open_source: false
license: Elastic-2.0
github: Arize-ai/phoenix
logo: https://github.com/Arize-ai.png?size=96
docs_url: https://arize.com/docs/phoenix
categories: [llm-observability]

tags: [llm, tracing, evals, opentelemetry, rag, notebooks]
platforms: [web]
company: Arize AI
languages: [python]
language: python
features:
  - OpenTelemetry-based tracing with auto-instrumentation
  - Evaluation library for relevance, hallucination, and more
  - Retrieval analysis for RAG pipelines
  - Runs locally, in a notebook, or in Docker
install: |
  pip install arize-phoenix
---

Phoenix focuses on helping you debug LLM and retrieval pipelines. It records traces through OpenTelemetry instrumentation, shows how documents were retrieved, and includes evaluators that score outputs for things like relevance and hallucination. It runs happily inside a Jupyter notebook, which suits data scientists.

Because it uses OpenTelemetry conventions, the traces can be shared with other tools later, which reduces lock-in.

The license is Elastic License 2.0. The source is public, but it is not an OSI-approved open source license, and it restricts offering the software as a managed service. For internal use that is rarely a problem, but check with your legal team.
