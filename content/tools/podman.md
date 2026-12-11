---
name: Podman
slug: podman
rank: 72
website: https://podman.io
description: Daemonless, rootless container engine with a Docker-compatible command line, backed by Red Hat.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: podman-container-tools/podman
logo: https://github.com/podman-container-tools.png?size=96
docs_url: https://docs.podman.io
categories: [containers]

tags: [containers, oci, rootless, docker-alternative, red-hat]
platforms: [linux, macos, windows]
company: Red Hat
languages: [go]
language: go
features:
  - No long-running daemon, each container is a normal child process
  - Rootless containers by default
  - Docker-compatible CLI, so alias docker=podman often works
  - Pods that group containers and generate Kubernetes YAML
  - Podman Desktop for a graphical interface
install: |
  brew install podman
---

Podman runs containers without a central daemon. Each container is started directly by the command, which has security benefits and fits well with systemd, and it can run entirely as an unprivileged user. The CLI mirrors Docker closely enough that many scripts work after a simple alias.

It also adds pods, groups of containers that share a network namespace the way they do in Kubernetes, and can export them as Kubernetes YAML. That makes it a handy local stepping stone to a cluster.

On macOS and Windows it runs inside a lightweight VM, which feels similar to Docker Desktop. Compose support has improved but still has rough edges with some projects. Choose it when you want a daemonless, rootless setup or avoid Docker's licensing terms for large companies.
