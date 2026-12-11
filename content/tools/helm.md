---
name: Helm
slug: helm
rank: 82
website: https://helm.sh
description: The package manager for Kubernetes, bundling manifests into versioned, configurable charts.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: helm/helm
logo: https://github.com/helm.png?size=96
docs_url: https://helm.sh/docs
categories: [kubernetes]

tags: [kubernetes, packaging, charts, templates, cncf]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Charts package templated Kubernetes manifests
  - values.yaml customizes each install
  - Releases with history and rollback
  - Public registries such as Artifact Hub and OCI repositories
install: |
  brew install helm
---

Helm lets you install a complex application on Kubernetes with one command. A chart bundles all the manifests plus a `values.yaml` of settings, and `helm install` renders the templates, applies them, and records a release you can upgrade or roll back. Thousands of ready-made charts for databases, ingress controllers, and monitoring stacks are published.

For your own applications it is a way to parameterize deployments across environments, and tools like Argo CD and Flux can install charts directly from Git.

The Go templating syntax in YAML is widely disliked. Indentation bugs and unreadable templates are a rite of passage. Kustomize takes a template-free approach, and many teams use both: Helm for third-party software, Kustomize for their own overlays.
