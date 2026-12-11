---
name: Temporal
slug: temporal
rank: 66
website: https://temporal.io
description: Durable execution platform where you write workflows as ordinary code and Temporal guarantees they run to completion despite failures.
tool_type: platform
pricing: freemium
open_source: true
license: MIT
github: temporalio/temporal
logo: https://github.com/temporalio.png?size=96
docs_url: https://docs.temporal.io
categories: [workflow-automation, message-queues]

tags: [workflows, durable-execution, orchestration, reliability, go]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Workflows and activities written in Go, Java, TypeScript, Python, .NET, and more
  - State is persisted so workflows survive crashes and deployments
  - Built-in retries, timers, and signals
  - Temporal Cloud or self-hosted
install: |
  brew install temporal
---

Temporal lets you write a long-running business process as normal code, such as charge the card, wait three days, send a reminder, and refund if no reply. The platform records each step, so if a worker crashes or you deploy new code mid-run, the workflow resumes where it left off. Retries, timers, and waiting for external signals are built in.

That model replaces a lot of hand-built state machines and queue plumbing. It forked from Uber's Cadence, and companies use it for payments, onboarding flows, data pipelines, and increasingly AI agents that need durable state.

Workflow code must be deterministic, which takes some getting used to, and the server is a serious system to operate, though Temporal Cloud can handle it. For simple background jobs, a queue is lighter. For multi-step, failure-prone processes, it is excellent.
