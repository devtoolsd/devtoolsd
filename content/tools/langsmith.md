---
name: LangSmith
slug: langsmith
rank: 64
website: https://www.langchain.com/langsmith
description: LangChain's platform for tracing, testing, and monitoring LLM applications, usable with or without LangChain.
tool_type: monitoring
pricing: freemium
open_source: false
docs_url: https://docs.smith.langchain.com
categories: [llm-observability]

tags: [llm, tracing, evals, langchain, langgraph, monitoring]
platforms: [web]
company: LangChain
features:
  - Traces for chains, agents, and arbitrary code
  - Datasets and evaluators for regression testing
  - Prompt hub and playground
  - Deployment tooling for LangGraph agents
---

LangSmith is the observability and evaluation service made by the LangChain team. It captures traces of what your application does, lets you build datasets from real traffic, and runs evaluators against them so you notice when a prompt change breaks something.

It works best with LangChain and LangGraph, where tracing turns on with an environment variable, but SDKs and OpenTelemetry support let you use it with other code. The platform also includes a prompt playground and deployment features for LangGraph agents.

It is a commercial hosted product with a free tier and a self-hosted enterprise option. If you already use the LangChain stack, it is the path of least resistance. Otherwise compare it with Langfuse, which is open source.
