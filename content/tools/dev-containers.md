---
name: Dev Containers
slug: dev-containers
rank: 62
website: https://containers.dev
description: Open specification and tooling for defining a full development environment in a container, supported by VS Code, JetBrains, and Codespaces.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: devcontainers/spec
logo: https://github.com/devcontainers.png?size=96
docs_url: https://containers.dev/overview
categories: [dev-environments, containers]

tags: [devcontainer, docker, vscode, reproducible, onboarding]
platforms: [macos, linux, windows]
features:
  - devcontainer.json describes image, extensions, and settings
  - Features add tools like Node, Go, or Docker with one line
  - CLI for building and running outside an editor
  - Works with VS Code, JetBrains, Codespaces, and others
install: |
  npm install -g @devcontainers/cli
---

A dev container is a Docker container set up for working inside, with your compiler, linters, databases, and editor extensions defined in a file that lives in the repository. Everyone on the team opens the project and gets the same environment, which ends the "works on my machine" arguments about tool versions.

The `devcontainer.json` format is an open specification, with reusable Features that add common tools in a line or two. VS Code popularized it, and JetBrains IDEs, Codespaces, and a CLI now support it.

It depends on Docker, which can be slow on some laptops, and file-system performance on macOS needs attention. Agents benefit too, because a dev container gives them a contained space to run commands. It is worth adopting for any project with more than a couple of contributors.
