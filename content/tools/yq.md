---
name: yq
slug: yq
rank: 66
website: https://mikefarah.gitbook.io/yq
description: Command-line processor for YAML, JSON, XML, and TOML that uses jq-like syntax, widely used to edit config files in scripts.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: mikefarah/yq
docs_url: https://mikefarah.gitbook.io/yq
categories: [cli-utilities]

tags: [yaml, json, xml, cli, kubernetes]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Read and update YAML while preserving comments
  - Convert between YAML, JSON, XML, and TOML
  - In-place editing with -i
  - Merge files and evaluate expressions
install: |
  brew install yq
---

Anyone who edits Kubernetes manifests, GitHub Actions workflows, or Docker Compose files from scripts eventually needs yq. It reads and updates YAML with an expression syntax inspired by jq, and it keeps comments and formatting intact, which sed cannot do.

It also converts between YAML, JSON, XML, and TOML, merges documents, and edits files in place with `-i`.

Be aware that two different tools share the name yq. This one is the Go program by Mike Farah, while another Python wrapper around jq exists, and they have different syntax. Check which one you have installed with `yq --version`.
