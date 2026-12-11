---
name: kind
slug: kind
rank: 62
website: https://kind.sigs.k8s.io
description: Runs Kubernetes clusters inside Docker containers, designed for testing Kubernetes itself and for CI pipelines.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: kubernetes-sigs/kind
logo: https://github.com/kubernetes-sigs.png?size=96
docs_url: https://kind.sigs.k8s.io/docs/user/quick-start
categories: [kubernetes]

tags: [kubernetes, docker, testing, ci, local]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Each node is a Docker container
  - Multi-node and high-availability topologies from a config file
  - Starts in under a minute on typical hardware
  - Load local images directly into the cluster
install: |
  brew install kind
  kind create cluster
---

kind, short for Kubernetes in Docker, spins up a cluster where each node is a container. Because there is no VM, it starts quickly and tears down cleanly, which makes it the standard choice for running integration tests in CI and for trying out operators or controllers.

A small YAML file can define multi-node layouts, extra port mappings, and custom Kubernetes versions. Commands like `kind load docker-image` copy a locally built image into the nodes, so you skip the registry.

It is meant for ephemeral clusters and is not tuned for long-running local development with storage persistence. For that, minikube or k3s may feel more natural.
