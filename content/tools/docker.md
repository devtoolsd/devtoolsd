---
name: Docker
slug: docker
rank: 96
website: https://docker.com
description: Platform for building, shipping, and running applications in containers, with images, Compose, and a large registry.
tool_type: devops
pricing: freemium
open_source: true
license: Apache-2.0
github: moby/moby
docs_url: https://docs.docker.com
categories: [containers, ci-cd]
tags: [containers, devops, deployment, images, compose]
platforms: [windows, macos, linux]
languages: [go]
language: go
company: Docker Inc.
featured: true
features:
  - Dockerfiles describe reproducible images
  - Docker Compose runs multi-container applications locally
  - Docker Hub and other registries for sharing images
  - BuildKit for fast, cached builds and multi-platform images
  - Docker Desktop for macOS and Windows
install: |
  brew install --cask docker
  # on Linux, follow the Docker Engine instructions at docs.docker.com
---

Docker made containers practical. An image bundles an application with its dependencies, and anyone can run it the same way on a laptop, a CI server, or a cloud host. That consistency ended a whole category of "works on my machine" problems and became the basis of modern deployment, from Kubernetes clusters to serverless container platforms.

Day to day, you write a Dockerfile, build an image, and use Compose to start your app with a database and cache alongside it. Dev containers extend the idea to the development environment itself, so a new teammate can open a repository and get a working setup.

The engine is open source, while Docker Desktop requires a paid subscription for larger companies, which pushed some teams toward Podman, Colima, or OrbStack. Keep images small, run as a non-root user, and scan them with a tool like Trivy. Containers also give coding agents a safer place to run commands.
