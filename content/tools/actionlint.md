---
name: actionlint
slug: actionlint
rank: 40
website: https://github.com/rhysd/actionlint
description: Static checker for GitHub Actions workflow files that finds syntax errors, bad expressions, and security issues.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: rhysd/actionlint
docs_url: https://github.com/rhysd/actionlint/tree/main/docs
categories: [ci-cd, code-quality]
tags: [github-actions, linter, yaml, ci, go]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Validates workflow syntax and context expressions
  - Checks action inputs and outputs
  - Integrates ShellCheck for run scripts
  - Detects some injection risks
install: |
  brew install actionlint
---

Debugging a GitHub Actions workflow by pushing commits is slow. actionlint reads your YAML locally and reports mistakes like undefined outputs, wrong matrix references, or untrusted input used in a script.

It runs in milliseconds and complements `act`, which executes workflows. Add it to pre-commit or an editor plugin and fewer pipelines will fail on silly errors.
