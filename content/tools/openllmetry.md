---
name: OpenLLMetry
slug: openllmetry
rank: 38
website: https://www.traceloop.com/openllmetry
description: OpenTelemetry-based instrumentation for LLM applications that sends traces from model calls and frameworks to any observability backend.
tool_type: monitoring
pricing: free
open_source: true
license: Apache-2.0
github: traceloop/openllmetry
logo: https://github.com/traceloop.png?size=96
docs_url: https://www.traceloop.com/docs/openllmetry
categories: [llm-observability, monitoring]
tags: [opentelemetry, tracing, llm, instrumentation, python]
platforms: [linux, macos, windows]
company: Traceloop
languages: [python]
language: python
features:
  - Auto-instruments OpenAI, Anthropic, LangChain, LlamaIndex, and more
  - Emits standard OpenTelemetry spans
  - Works with Datadog, Grafana, Honeycomb, and other backends
  - Also available for JavaScript
install: |
  pip install traceloop-sdk
---

OpenLLMetry takes the view that LLM calls are just another thing to trace. One initialization call patches popular SDKs, so prompts, completions, token counts, and latency become spans in the observability stack you already run.

Its conventions helped shape OpenTelemetry's work on generative AI. If you prefer a dedicated LLM interface with prompt management, Langfuse and Phoenix go further. If you want to avoid another vendor, this keeps data in your existing tools.
