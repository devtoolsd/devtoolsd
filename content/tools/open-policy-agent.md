---
name: Open Policy Agent
slug: open-policy-agent
rank: 54
website: https://www.openpolicyagent.org
description: General-purpose policy engine that decides allow or deny using rules written in Rego, used for Kubernetes admission, APIs, and CI checks.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: open-policy-agent/opa
logo: https://github.com/open-policy-agent.png?size=96
docs_url: https://www.openpolicyagent.org/docs
categories: [security, kubernetes]
tags: [policy, rego, authorization, cncf, admission-control]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Rego language for expressing policies as data queries
  - Embeds as a library or runs as a sidecar service
  - Gatekeeper enforces policy in Kubernetes
  - Conftest checks configuration files in CI
install: |
  brew install opa
---

OPA separates the decision from the application. Your service asks "can this user do this?" and OPA evaluates policies against the input and returns an answer, so rules live in one place instead of scattered conditionals.

Teams use it for Kubernetes admission control, Terraform plan checks, and API authorization. Rego has a learning curve and tests are essential. Kyverno offers a YAML-native alternative for Kubernetes.
