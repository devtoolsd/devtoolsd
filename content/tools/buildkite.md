---
name: Buildkite
slug: buildkite
rank: 48
website: https://buildkite.com
description: CI/CD platform where you run the build agents on your own infrastructure while Buildkite hosts the control plane.
tool_type: devops
pricing: paid
open_source: false
docs_url: https://buildkite.com/docs
categories: [ci-cd]

tags: [ci, cd, self-hosted-agents, pipelines, monorepo]
platforms: [web, linux, macos]
company: Buildkite
features:
  - Hybrid model with agents on your machines
  - Dynamic pipelines generated at runtime
  - Strong monorepo and large-scale support
  - Hosted agents also available
---

Buildkite splits CI into two parts. They run the web interface and scheduler, and you run the agents on your own servers, cloud instances, or Kubernetes cluster. That means your code and secrets never leave your network, and you control the hardware and cost.

Pipelines can be generated dynamically by a script, which makes it a favorite for big monorepos where the set of jobs depends on what changed. Several large engineering organizations use it for that reason.

You pay per user and manage your own build fleet, so it needs more effort than a fully hosted service. It is a strong fit for companies with heavy build workloads and the engineers to look after agents.
