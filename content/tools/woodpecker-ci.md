---
name: Woodpecker CI
slug: woodpecker-ci
rank: 36
website: https://woodpecker-ci.org
description: Community-driven, container-native CI engine forked from Drone, simple to self-host and integrated with Gitea and Forgejo.
tool_type: devops
pricing: free
open_source: true
license: Apache-2.0
github: woodpecker-ci/woodpecker
logo: https://github.com/woodpecker-ci.png?size=96
docs_url: https://woodpecker-ci.org/docs/intro
categories: [ci-cd]

tags: [ci, self-hosted, containers, gitea, forgejo, go]
platforms: [linux]
languages: [go]
language: go
features:
  - Each step runs in a container
  - Works with Gitea, Forgejo, GitHub, GitLab, and Bitbucket
  - Simple YAML pipelines
  - Lightweight server and agents
install: |
  docker pull woodpeckerci/woodpecker-server
---

Woodpecker started as a community fork of Drone CI after Drone changed its license, and it kept the small, container-first design. Every pipeline step is a container image, which keeps the system simple and lets you bring your own tools without plugins.

It pairs naturally with Gitea and Forgejo for a fully self-hosted setup, and also connects to GitHub, GitLab, and Bitbucket. The server and agent are light on resources.

It has a smaller community and fewer ready-made integrations than the big hosted services. If you self-host your forge and want CI that stays out of your way, it is a good match.
