---
name: Dokku
slug: dokku
rank: 42
website: https://dokku.com
description: Docker-powered mini-Heroku that runs on a single server and deploys with git push.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: dokku/dokku
logo: https://github.com/dokku.png?size=96
docs_url: https://dokku.com/docs
categories: [paas-hosting]

tags: [self-hosted, paas, docker, buildpacks, git-push]
platforms: [linux]
languages: [shell, go]
language: go
features:
  - git push deployment with buildpacks or Dockerfiles
  - Plugins for Postgres, Redis, and Let's Encrypt
  - Zero-downtime deploys
  - Runs on a single small server
install: |
  # follow the current bootstrap steps at dokku.com/docs/getting-started/installation
---

Dokku is a self-hosted PaaS small enough to run on a single server. You push code with Git, and it builds an image using buildpacks or your Dockerfile, starts the container, and routes traffic to it through Nginx. Plugins add databases, caches, and TLS certificates.

It has been around since 2013 and is stable and well understood. Because it is just Docker plus scripts, it is easy to inspect and fix when something breaks.

It does not cluster across machines by itself, so it fits personal projects and small production loads. Coolify offers a similar idea with a web interface. If you like terminal workflows and Heroku's model, Dokku is a lean choice.
