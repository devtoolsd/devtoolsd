---
name: Colima
slug: colima
rank: 50
website: https://github.com/abiosoft/colima
description: Minimal way to run Docker and containerd on macOS and Linux, using Lima virtual machines with almost no configuration.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: abiosoft/colima
docs_url: https://github.com/abiosoft/colima#readme
categories: [containers]

tags: [docker, macos, lima, containerd, kubernetes]
platforms: [macos, linux]
languages: [go]
language: go
features:
  - colima start creates a VM with a Docker runtime
  - Optional containerd and Kubernetes
  - Configurable CPU, memory, and disk
  - Works with the standard Docker CLI
install: |
  brew install colima docker
  colima start
---

Colima gives you a Docker environment on macOS without the Docker Desktop application. It starts a lightweight Lima VM, exposes the Docker socket, and your existing `docker` CLI talks to it as usual. Settings for CPU, memory, and disk are a flag away.

It is open source, free for any use, and scriptable, which suits people who prefer to manage tools from the terminal. It can also run containerd or a small Kubernetes cluster.

There is no graphical dashboard, and troubleshooting networking and volume mounts sometimes means learning about Lima. It is a solid option for developers who want an open alternative that stays out of their way.
