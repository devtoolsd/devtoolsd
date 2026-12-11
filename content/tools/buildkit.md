---
name: BuildKit
slug: buildkit
rank: 54
website: https://github.com/moby/buildkit
description: Next-generation container image builder behind docker build, with parallel execution, smart caching, and cross-platform builds.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: moby/buildkit
logo: https://github.com/moby.png?size=96
docs_url: https://docs.docker.com/build/buildkit
categories: [containers]

tags: [docker, build, cache, multi-platform, oci]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Builds independent stages in parallel
  - Content-addressed cache that can be exported to a registry
  - Build secrets and SSH forwarding
  - Multi-platform images through buildx
install: |
  docker buildx create --use
---

BuildKit is the engine that runs your Dockerfile build. It turns the file into a graph of steps, skips the ones whose inputs have not changed, runs unrelated stages in parallel, and can export its cache to a registry so CI machines share work. Most people use it through `docker build` or `docker buildx` without noticing.

It added features that made Dockerfiles safer and faster to work with, including build secrets that never land in image layers, SSH agent forwarding, and cache mounts for package managers. Buildx uses it to produce multi-architecture images for ARM and x86 in one command.

You rarely run it directly, but understanding it helps when builds are slow. Order your Dockerfile so rarely changing steps come first, and use cache mounts.
