---
name: Gitea
slug: gitea
rank: 56
website: https://about.gitea.com
description: Lightweight, self-hosted Git service written in Go, with issues, pull requests, packages, and GitHub Actions-compatible CI.
tool_type: platform
pricing: freemium
open_source: true
license: MIT
github: go-gitea/gitea
logo: https://github.com/go-gitea.png?size=96
docs_url: https://docs.gitea.com
categories: [version-control, ci-cd]

tags: [git, self-hosted, go, forge, actions]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Single binary that runs on a small server
  - Issues, pull requests, wikis, and project boards
  - Gitea Actions with a workflow syntax similar to GitHub Actions
  - Package registry for many ecosystems
  - Hosted option available from the company
install: |
  docker run -d --name gitea -p 3000:3000 -p 2222:22 -v gitea:/data gitea/gitea
---

Gitea is a self-hosted Git forge that you can run on a Raspberry Pi. It ships as one Go binary, uses little memory, and gives you the parts of GitHub most small teams rely on: repositories, pull requests, issues, wikis, a package registry, and CI. Gitea Actions reads workflows written in nearly the same syntax as GitHub Actions, so many existing pipelines run with small edits.

It began as a fork of Gogs and has a long community history. In 2022 the creation of a company to steward the project upset some contributors, and a group of them forked it into Forgejo.

If you want to control your own code hosting without the weight of GitLab, Gitea is a pleasant option. Compare it with Forgejo's governance and release policies before choosing, since the two have diverged.
