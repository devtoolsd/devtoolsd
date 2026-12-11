---
name: Dagger
slug: dagger
rank: 52
website: https://dagger.io
description: Programmable CI/CD engine that runs pipelines as containers, with SDKs for Go, Python, TypeScript, and more.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: dagger/dagger
logo: https://github.com/dagger.png?size=96
docs_url: https://docs.dagger.io
categories: [ci-cd, containers]

tags: [ci, pipelines, containers, sdk, portable]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Write pipelines in real programming languages
  - Same pipeline runs on a laptop and in any CI system
  - Aggressive caching built on BuildKit
  - Modules for sharing pipeline components
  - Supports building AI agent workflows
install: |
  brew install dagger/tap/dagger
---

Dagger lets you write your build and test pipeline as code, in Go, Python, or TypeScript, instead of YAML. The engine runs each step in containers with strong caching, so the same pipeline behaves identically on your laptop and in any CI service. No more pushing a commit just to see if the YAML is valid.

It was created by Solomon Hykes, who also started Docker, and builds on BuildKit. Modules allow teams to share reusable pipeline pieces, and the engine has gained support for orchestrating LLM agent workflows.

Adopting it means rewriting existing pipelines and teaching teammates a new model, and your CI provider still triggers the runs. It pays off for teams tired of CI-specific lock-in and for projects with complicated build graphs.
