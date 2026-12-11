---
name: act
slug: act
rank: 58
website: https://nektosact.com
description: Runs GitHub Actions workflows locally in Docker so you can test pipelines without pushing commits.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: nektos/act
logo: https://github.com/nektos.png?size=96
docs_url: https://nektosact.com
categories: [ci-cd, testing]

tags: [github-actions, docker, local, debugging, go]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Reads your .github/workflows files
  - Runs jobs in Docker containers that mimic GitHub runners
  - Supports secrets, matrix builds, and event payloads
  - Faster feedback than push-and-wait
install: |
  brew install act
---

`act` reads your workflow files and runs the jobs on your own machine using Docker. It saves the familiar loop of editing YAML, committing, pushing, and waiting two minutes to find out you misspelled a key. Run `act` or `act pull_request` and see output immediately.

It is not an exact replica of GitHub's runners. The default images are slimmer, some hosted features are unavailable, and macOS or Windows jobs cannot run in Linux containers. Treat it as a quick check rather than a guarantee.

For anything beyond simple workflows, expect to tweak images and pass secrets by hand. It is still one of the most practical tools for anyone who edits Actions files regularly.
