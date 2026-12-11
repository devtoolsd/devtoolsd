---
name: lazydocker
slug: lazydocker
rank: 58
website: https://github.com/jesseduffield/lazydocker
description: Terminal UI for managing Docker containers, images, volumes, and Compose services with logs and stats in one view.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: jesseduffield/lazydocker
docs_url: https://github.com/jesseduffield/lazydocker#readme
categories: [cli-utilities, containers]

tags: [docker, tui, containers, compose, go]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Lists containers and services with live CPU and memory graphs
  - Stream logs and exec into containers with a keypress
  - Restart, stop, and prune from a menu
  - Supports Docker Compose projects
install: |
  brew install lazydocker
---

lazydocker applies the same idea as lazygit to containers. A single window shows running containers, their logs, resource graphs, and the config behind them, and keys let you restart services, open a shell, or clean up dangling images. It saves you from typing long `docker` commands repeatedly.

It understands Docker Compose, grouping containers by service, and lets you run custom commands from a config file.

It is a convenience layer rather than a replacement for learning Docker. It can also speed up local debugging when several services are misbehaving at once. For clusters, k9s plays the same role.
