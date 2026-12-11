---
name: Nomad
slug: nomad
rank: 44
website: https://developer.hashicorp.com/nomad
description: Simple workload orchestrator from HashiCorp that schedules containers, VMs, and binaries across a cluster as a lighter alternative to Kubernetes.
tool_type: devops
pricing: freemium
open_source: false
license: BUSL-1.1
github: hashicorp/nomad
logo: https://github.com/hashicorp.png?size=96
docs_url: https://developer.hashicorp.com/nomad/docs
categories: [containers, infrastructure-as-code]
tags: [orchestration, scheduling, hashicorp, containers, single-binary]
platforms: [linux, macos, windows]
company: HashiCorp
languages: [go]
language: go
features:
  - One binary for servers and clients
  - Runs Docker containers, raw executables, and VMs
  - Job specs in HCL
  - Integrates with Consul and Vault
install: |
  brew install hashicorp/tap/nomad
---

Nomad schedules work across machines with far fewer moving parts than Kubernetes. A cluster is a handful of binaries, and a job file describes what to run. It handles batch jobs and non-container workloads that Kubernetes treats awkwardly.

Companies such as Cloudflare have used it at scale. The ecosystem is much smaller than Kubernetes, and the license change in 2023 gave some organizations pause. It is a good fit for small platform teams that value simplicity.
