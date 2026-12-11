---
name: kubectl
slug: kubectl
rank: 82
website: https://kubernetes.io/docs/reference/kubectl
description: The official Kubernetes command-line tool for inspecting and changing cluster resources, viewing logs, and running debug sessions.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: kubernetes/kubectl
logo: https://github.com/kubernetes.png?size=96
docs_url: https://kubernetes.io/docs/reference/kubectl
categories: [kubernetes, cli-utilities]
tags: [kubernetes, cli, cluster, debugging, yaml]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - get, describe, apply, delete, and logs commands
  - exec and port-forward for debugging
  - Contexts for switching clusters
  - Plugins through krew
install: |
  brew install kubectl
---

Every Kubernetes user ends up fluent in a few kubectl commands: `get pods`, `describe`, `logs -f`, `apply -f`, and `exec -it`. It reads your kubeconfig, talks to the API server, and prints whatever the cluster says.

Be careful with the current context, since running a delete against production by mistake is a classic accident. Tools like k9s, kubectx, and krew plugins smooth the experience.
