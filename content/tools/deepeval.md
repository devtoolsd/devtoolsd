---
name: DeepEval
slug: deepeval
rank: 46
website: https://deepeval.com
description: Python testing framework for LLM applications that works like pytest, with built-in metrics for RAG, agents, and safety.
tool_type: testing
pricing: free
open_source: true
license: Apache-2.0
github: confident-ai/deepeval
logo: https://github.com/confident-ai.png?size=96
docs_url: https://deepeval.com/docs/getting-started
categories: [llm-observability, testing]

tags: [llm, evals, pytest, rag, metrics, python]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Write LLM tests as ordinary pytest functions
  - Metrics for faithfulness, relevance, hallucination, and task completion
  - Synthetic dataset generation
  - Works in CI pipelines
install: |
  pip install deepeval
---

DeepEval brings the unit-testing habit to LLM work. You write test cases in pytest style, pick metrics such as faithfulness or answer relevance, and run them locally or in CI. It ships a large catalog of metrics for retrieval pipelines and agents.

It can also generate synthetic test sets from your documents, which helps when you have no labeled data yet.

Most metrics rely on an LLM as judge, so scores carry noise and cost tokens. Treat them as signals, calibrate against human review, and keep the number of metrics small enough to understand.
