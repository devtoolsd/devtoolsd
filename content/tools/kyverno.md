---
name: Kyverno
slug: kyverno
rank: 42
website: https://kyverno.io
description: Kubernetes-native policy engine that validates, mutates, and generates resources using policies written in YAML.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: kyverno/kyverno
logo: https://github.com/kyverno.png?size=96
docs_url: https://kyverno.io/docs
categories: [kubernetes, security]
tags: [policy, admission-control, kubernetes, cncf, yaml]
platforms: [linux]
languages: [go]
language: go
features:
  - Policies as Kubernetes resources, no new language
  - Validate, mutate, generate, and clean up resources
  - Image signature verification
  - Policy reports and a CLI for CI
install: |
  helm install kyverno kyverno/kyverno -n kyverno --create-namespace
---

Kyverno lets cluster operators write policies in the same YAML they use for everything else. A policy can require labels, block privileged containers, or add default settings automatically, and it can verify image signatures with Cosign.

If you find Rego awkward, it is much easier to adopt for Kubernetes-only needs. OPA is more general and better when policies must apply beyond clusters.
