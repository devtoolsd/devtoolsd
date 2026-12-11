---
name: Kubernetes
slug: kubernetes
rank: 95
website: https://kubernetes.io
description: Open-source system for automating deployment, scaling, and management of containerized applications across clusters.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: kubernetes/kubernetes
logo: https://github.com/kubernetes.png?size=96
docs_url: https://kubernetes.io/docs
categories: [containers, kubernetes]

tags: [orchestration, cncf, containers, cloud-native, declarative]
platforms: [linux]
languages: [go]
language: go
features:
  - Declarative desired state reconciled by controllers
  - Self-healing, rolling updates, and autoscaling
  - Service discovery and load balancing
  - Extensible through custom resources and operators
  - Offered as a managed service by every major cloud
install: |
  brew install kubectl
  # then connect to a cluster, for example a local one with kind or minikube
---

Kubernetes came out of Google's experience running Borg and became the standard way to run containers at scale. You describe what you want, such as three replicas of this image behind a service, and controllers keep reconciling the cluster toward that state, restarting failures and shifting load as needed. Nearly every cloud sells it as a managed service.

Its extension model is what made it a platform. Custom resources and operators let teams encode operational knowledge, so databases, certificates, and message queues can be managed through the same API. A huge ecosystem of tools in the CNCF landscape builds on it.

It is also notorious for complexity. Networking, storage, upgrades, and security all demand attention, and many small teams would be happier on a simpler platform like Cloud Run, Fly.io, or plain containers on a VM. Adopt it when you need what it gives you, not because everyone else has.
