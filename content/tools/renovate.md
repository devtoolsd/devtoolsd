---
name: Renovate
slug: renovate
rank: 68
website: https://docs.renovatebot.com
description: Automated dependency update bot that opens grouped, configurable pull requests for dozens of package managers.
tool_type: devops
pricing: free
open_source: true
license: AGPL-3.0
github: renovatebot/renovate
logo: https://github.com/renovatebot.png?size=96
docs_url: https://docs.renovatebot.com
categories: [package-managers, ci-cd]

tags: [dependencies, automation, pull-requests, updates, monorepo]
platforms: [web, linux]
company: Mend
languages: [typescript]
language: typescript
features:
  - Supports npm, pip, Maven, Docker, Terraform, Helm, and many more
  - Grouping rules, schedules, and auto-merge
  - Works with GitHub, GitLab, Bitbucket, Azure DevOps, and Gitea
  - Self-hosted runner or the hosted Mend app
install: |
  npx renovate
---

Renovate watches your dependency files and opens pull requests when new versions appear. Its configuration is far richer than most alternatives: you can group related updates, set quiet hours, auto-merge safe patches, pin Docker digests, and write custom regex managers for odd files.

That flexibility is why large monorepos and platform teams like it. It supports a huge range of ecosystems beyond npm and pip, including Docker images, Helm charts, Terraform providers, and GitHub Actions.

The configuration can get complicated, and a poorly tuned setup floods you with PRs. Start with a shared preset and group aggressively. Dependabot is simpler and built into GitHub, which is often enough for smaller projects.
