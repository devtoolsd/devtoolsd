---
name: OSV-Scanner
slug: osv-scanner
rank: 40
website: https://google.github.io/osv-scanner
description: Google's scanner that checks your dependencies against the OSV vulnerability database across many ecosystems.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: google/osv-scanner
logo: https://github.com/google.png?size=96
docs_url: https://google.github.io/osv-scanner
categories: [security, package-managers]
tags: [vulnerabilities, dependencies, osv, supply-chain, go]
platforms: [linux, macos, windows]
company: Google
languages: [go]
language: go
features:
  - Reads lockfiles, SBOMs, and Git repositories
  - Uses the open OSV database
  - Suggests fixes where possible
  - GitHub Action for pull requests
install: |
  go install github.com/google/osv-scanner/v2/cmd/osv-scanner@latest
---

OSV-Scanner reads your lockfiles and reports known vulnerabilities from the OSV database, which aggregates advisories for npm, PyPI, Go, Rust, and more. It is free, open, and simple to run in CI.

Compared with Dependabot, it is a scanner rather than an updater. Not every flagged package is exploitable in your usage, so triage findings instead of treating the list as a to-do.
