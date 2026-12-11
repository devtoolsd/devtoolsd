---
name: Langfuse
slug: langfuse
rank: 72
website: https://langfuse.com
description: Open-source LLM engineering platform for tracing, prompt management, evaluations, and usage analytics.
tool_type: monitoring
pricing: freemium
open_source: true
license: MIT
github: langfuse/langfuse
logo: https://github.com/langfuse.png?size=96
docs_url: https://langfuse.com/docs
categories: [llm-observability]

tags: [llm, tracing, evals, prompts, observability, self-hosted]
platforms: [web]
languages: [typescript]
language: typescript
features:
  - Nested traces that show every model call, tool call, and retrieval step
  - Prompt versioning with deploy labels
  - Evaluation with LLM judges, user feedback, and datasets
  - Cost and latency tracking
  - SDKs for Python and JavaScript, plus OpenTelemetry support
install: |
  docker compose up
---

Langfuse gives you a place to see what your LLM application actually did. Each request becomes a trace with nested spans for model calls, tool calls, and retrieval, along with token counts, cost, and latency. When a user says an answer was wrong, you can find the trace and read exactly what the model saw.

Beyond tracing it offers prompt management with versions and labels, datasets for regression tests, and evaluation workflows that mix human review and LLM judges.

You can self-host it with Docker or use the cloud service, which matters for teams with data-handling rules. The open-source version covers most needs. If you are building an LLM feature that real users will touch, instrumenting it early saves a lot of guessing later.
