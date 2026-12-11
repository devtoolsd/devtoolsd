---
name: minikube
slug: minikube
rank: 54
website: https://minikube.sigs.k8s.io
description: Runs a local single-node Kubernetes cluster in a VM or container for learning and development.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: kubernetes/minikube
logo: https://github.com/kubernetes.png?size=96
docs_url: https://minikube.sigs.k8s.io/docs
categories: [kubernetes]

tags: [kubernetes, local, development, learning]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Single command to start a cluster
  - Drivers for Docker, Podman, VirtualBox, and others
  - Add-ons such as ingress, dashboard, and metrics-server
  - Supports multiple profiles and clusters
install: |
  brew install minikube
  minikube start
---

minikube is the long-standing way to get a Kubernetes cluster on your laptop. Run `minikube start` and it creates a single-node cluster using Docker, Podman, or a hypervisor, then configures `kubectl` for you. Add-ons switch on useful pieces like an ingress controller or the dashboard with one command.

It is part of the official Kubernetes project, which makes it a safe choice for tutorials and documentation.

For testing multi-node setups or CI, kind starts faster and uses fewer resources. For a lightweight production-like cluster, k3s is a better fit. minikube remains good for learning and for trying add-ons in an environment that mimics a real cluster.
