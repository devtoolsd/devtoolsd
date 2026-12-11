---
name: Laminar
slug: laminar
rank: 30
website: https://laminar.sh
description: Open-source observability platform built for long-running AI agents, with trace views, evals, and browser session recordings.
tool_type: monitoring
pricing: freemium
open_source: true
license: Apache-2.0
github: lmnr-ai/lmnr
logo: https://github.com/lmnr-ai.png?size=96
docs_url: https://docs.lmnr.ai
categories: [llm-observability]
tags: [agents, tracing, observability, evals, opentelemetry]
platforms: [web]
languages: [rust, typescript]
language: rust
features:
  - Traces tuned for agents with many steps
  - Sessions that replay browser agents
  - Evaluations over datasets
  - OpenTelemetry-compatible SDKs
---

Agents that run for minutes or hours produce traces that classic request-based tools handle badly. Laminar organizes those long runs into readable timelines and can replay what a browser agent saw, which helps when a task fails on step forty.

It is newer and smaller than Langfuse, with a Rust backend for ingest speed. It is worth a look if you run agents that wander through many tools.
