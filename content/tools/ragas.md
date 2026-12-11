---
name: Ragas
slug: ragas
rank: 50
website: https://www.ragas.io
description: Evaluation toolkit for retrieval-augmented generation pipelines, measuring context quality, faithfulness, and answer relevance.
tool_type: testing
pricing: free
open_source: true
license: Apache-2.0
github: vibrantlabsai/ragas
logo: https://github.com/vibrantlabsai.png?size=96
docs_url: https://docs.ragas.io
categories: [llm-observability, testing]

tags: [rag, evals, metrics, retrieval, python]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Metrics for context precision, context recall, faithfulness, and answer relevance
  - Test set generation from your documents
  - Integrations with LangChain and LlamaIndex
  - Tracing hooks for popular observability tools
install: |
  pip install ragas
---

Ragas popularized a vocabulary for judging RAG systems: did retrieval find the right passages, and did the answer stick to them? Its metrics separate those two questions, which makes it easier to tell whether a bad answer came from the retriever or the generator.

It can also create test questions from your own corpus, giving you a starting evaluation set without weeks of labeling.

As with other LLM-judged metrics, results depend on the judge model and need spot checks. It is best used to compare versions of your pipeline against each other over time, rather than to produce a single absolute score.
