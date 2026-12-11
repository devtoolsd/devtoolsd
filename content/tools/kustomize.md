---
name: Kustomize
slug: kustomize
rank: 58
website: https://kustomize.io
description: Template-free way to customize Kubernetes manifests with overlays and patches, built into kubectl.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: kubernetes-sigs/kustomize
logo: https://github.com/kubernetes-sigs.png?size=96
docs_url: https://kubectl.docs.kubernetes.io/references/kustomize
categories: [kubernetes]

tags: [kubernetes, overlays, patches, yaml, gitops]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Base manifests plus per-environment overlays
  - Strategic merge and JSON patches
  - Generators for ConfigMaps and Secrets
  - Available as kubectl apply -k
install: |
  brew install kustomize
---

Kustomize starts from plain, valid Kubernetes YAML and layers changes on top. You keep a base, then create overlays for staging and production that patch replica counts, image tags, or labels. Because there are no templates, every file remains readable and can be applied by itself.

It ships inside `kubectl` as `kubectl apply -k`, and GitOps tools support it natively. Generators create ConfigMaps and Secrets with hashed names, so changing the content triggers a rollout.

It is excellent for small variations on your own manifests and awkward for heavy parameterization, where Helm's values are more convenient. Many teams render a Helm chart and then patch it with Kustomize.
