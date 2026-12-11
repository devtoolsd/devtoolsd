---
name: GitHub Actions
slug: github-actions
rank: 94
website: https://github.com/features/actions
description: GitHub's built-in automation and CI/CD platform, with workflows defined in YAML and a marketplace of reusable actions.
tool_type: devops
pricing: freemium
open_source: false
docs_url: https://docs.github.com/en/actions
categories: [ci-cd]

tags: [ci, cd, workflows, github, automation, yaml]
platforms: [web, linux, macos, windows]
company: GitHub
features:
  - Workflows in .github/workflows triggered by pushes, PRs, schedules, and more
  - Hosted runners for Linux, macOS, and Windows, plus self-hosted runners
  - Matrix builds and reusable workflows
  - Marketplace with thousands of actions
  - Free minutes for public repositories
---

GitHub Actions is the default CI system for a huge share of projects. You put a YAML file under `.github/workflows`, say what events should trigger it, and list the jobs and steps. Runners are provided for Linux, macOS, and Windows, and you can add your own for special hardware or private networks.

The marketplace is both its strength and a risk. Reusable actions save a lot of time, but each one runs with access to your repository and secrets. Supply-chain attacks on popular actions have happened, so pin third-party actions to a full commit SHA, limit token permissions, and prefer official ones.

Complex pipelines can turn into YAML spaghetti, and debugging means pushing commits and waiting. Tools like `act` help you test locally, and Dagger offers a way to write pipelines in real code. For most projects hosted on GitHub, though, Actions is the obvious starting point.
