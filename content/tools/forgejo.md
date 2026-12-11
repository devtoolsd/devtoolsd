---
name: Forgejo
slug: forgejo
rank: 46
website: https://forgejo.org
description: Community-governed, self-hosted Git forge forked from Gitea, run by Codeberg e.V. and powering Codeberg.
tool_type: platform
pricing: free
open_source: true
license: GPL-3.0-or-later
docs_url: https://forgejo.org/docs
categories: [version-control, ci-cd]

tags: [git, self-hosted, go, forge, community, federation]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Lightweight forge with issues, pull requests, and packages
  - Forgejo Actions compatible with GitHub Actions workflows
  - Non-profit governance under Codeberg e.V.
  - Work toward federation between instances
install: |
  docker run -d --name forgejo -p 3000:3000 -p 2222:22 -v forgejo:/data codeberg.org/forgejo/forgejo:latest
---

Forgejo started in 2022 as a soft fork of Gitea, created by people who were uneasy about a for-profit company taking control of the project. It is governed by the Codeberg non-profit and runs the Codeberg.org hosting service, which has become a popular home for open-source projects leaving commercial platforms.

Technically it looks a lot like Gitea, with issues, pull requests, packages, and an Actions-compatible CI. The differences show up in governance, release cadence, and long-term plans such as federation, which would let users on different instances interact.

It is a good choice if you care about community ownership of your tools. The canonical repository lives on Codeberg rather than GitHub, so it takes a different habit to follow its development. For pure ease of setup, Gitea and Forgejo are about equal.
