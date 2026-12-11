---
name: GitHub CLI
slug: github-cli
rank: 84
website: https://cli.github.com
description: Official command-line tool for GitHub that handles pull requests, issues, releases, and Actions runs without leaving the terminal.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: cli/cli
logo: https://github.com/cli.png?size=96
docs_url: https://cli.github.com/manual
categories: [version-control, ci-cd]

tags: [github, cli, pull-requests, automation, go]
platforms: [macos, linux, windows]
company: GitHub
languages: [go]
language: go
features:
  - gh pr create, checkout, review, and merge
  - gh issue, gh release, and gh repo commands
  - gh run watch for following workflow runs
  - gh api for calling any REST or GraphQL endpoint
  - Extensions written by the community
install: |
  brew install gh
---

The `gh` command brings GitHub to your shell. You can open a pull request after pushing a branch, check out a colleague's PR to test it, watch a workflow run until it finishes, and cut a release, all without opening a browser. Output is script-friendly, with JSON flags and templating.

The `gh api` command is the hidden gem. It calls any REST or GraphQL endpoint with your authentication already handled, so one-off automation takes minutes instead of an afternoon spent on tokens.

Coding agents use it heavily, because a shell tool that can read issues and open PRs is easy to hand to a model. Remember that an agent with `gh` access acts with your permissions, so scope tokens carefully.
