---
name: OrbStack
slug: orbstack
rank: 68
website: https://orbstack.dev
description: Fast, light macOS app for running Docker containers and Linux machines, positioned as a Docker Desktop replacement.
tool_type: devops
pricing: freemium
open_source: false
docs_url: https://docs.orbstack.dev
categories: [containers]

tags: [docker, macos, linux-vm, kubernetes, performance]
platforms: [macos]
company: OrbStack
features:
  - Starts in seconds with low memory and CPU use
  - Docker-compatible engine and optional Kubernetes
  - Lightweight Linux VMs
  - Fast file sharing and network access to containers by hostname
install: |
  brew install --cask orbstack
---

OrbStack focuses on one thing: making containers on a Mac feel fast. It launches in a couple of seconds, uses far less battery and memory than Docker Desktop, and gives each container a hostname you can open in the browser. File sharing between host and container is quick, which matters for large Node projects.

Beyond Docker it can run full Linux machines and a local Kubernetes cluster. The CLI and API are compatible with Docker, so existing Compose files work.

It is closed source, and free only for personal use. Companies need a paid license. If you are on a Mac and annoyed by Docker Desktop's resource appetite, it is worth a trial. If you need open source or Linux support, look at Podman or Colima.
