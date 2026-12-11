---
name: k9s
slug: k9s
rank: 74
website: https://k9scli.io
description: Terminal UI for Kubernetes that lets you browse, inspect, and manage cluster resources with keyboard shortcuts.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0
github: derailed/k9s
docs_url: https://k9scli.io/topics/commands
categories: [kubernetes]

tags: [kubernetes, tui, terminal, kubectl, monitoring]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Live view of pods, deployments, services, and more
  - Logs, shell, and port-forward with a keypress
  - Switch contexts and namespaces quickly
  - Plugins, skins, and custom views
install: |
  brew install k9s
---

k9s turns `kubectl get pods -w` into a navigable interface. Type a resource name, move with arrow keys, press `l` to see logs, `s` to open a shell, `d` to describe. It updates live, so you can watch a rollout while you work. People who spend their days debugging clusters often cannot go back to raw kubectl.

It reads your kubeconfig, supports multiple contexts, and has a plugin system for custom actions. Skins let you theme it, and a built-in benchmark and Pulse view show cluster health.

It is a convenience, not a substitute for understanding the API. Be careful with delete and edit commands, since a keypress acts on real resources. Read-only mode exists for safer exploration of production.
