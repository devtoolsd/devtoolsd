---
name: Gitleaks
slug: gitleaks
rank: 60
website: https://gitleaks.io
description: Scans Git repositories, files, and history for hardcoded secrets such as API keys and tokens.
tool_type: security
pricing: free
open_source: true
license: MIT
github: gitleaks/gitleaks
logo: https://github.com/gitleaks.png?size=96
docs_url: https://github.com/gitleaks/gitleaks#readme
categories: [security]

tags: [secrets, git, scanning, ci, pre-commit]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Scans commit history and working trees
  - Configurable regex rules and allowlists
  - Pre-commit hook and CI action
  - Output in JSON, SARIF, and more
install: |
  brew install gitleaks
---

Secrets committed to Git are one of the most common causes of breaches. Gitleaks searches the full history of a repository for patterns that look like keys and tokens, and you can run it as a pre-commit hook to stop a leak before it is created.

Rules are defined in a TOML file, so you can add patterns for your own internal tokens and mark false positives as allowed.

If a real secret has been committed, rewriting history is not enough. Revoke and rotate it immediately, since it may already be copied. TruffleHog adds verification of whether detected credentials are still valid.
