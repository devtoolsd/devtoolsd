---
name: Talos Linux
slug: talos-linux
rank: 36
website: https://www.talos.dev
description: Minimal, immutable Linux distribution built only to run Kubernetes, managed entirely through an API with no SSH or shell.
tool_type: devops
pricing: free
open_source: true
license: MPL-2.0
github: siderolabs/talos
logo: https://github.com/siderolabs.png?size=96
docs_url: https://www.talos.dev/latest
categories: [kubernetes]
tags: [kubernetes, immutable, linux, security, operating-system]
platforms: [linux]
company: Sidero Labs
languages: [go]
language: go
features:
  - No SSH, no shell, no package manager
  - Configured by declarative machine configs through an API
  - Runs on bare metal, cloud, and edge
  - Built-in Kubernetes bootstrapping
install: |
  brew install siderolabs/tap/talosctl
---

Talos removes everything from the operating system that is not needed to run Kubernetes. You manage nodes through an authenticated API and `talosctl`, so there is no login shell to compromise and no configuration drift.

That strictness appeals to platform teams and homelab enthusiasts who want a hardened cluster. Debugging takes different habits, since you cannot just SSH in, and the learning curve is real.
