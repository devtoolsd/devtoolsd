---
name: OpenSSF Scorecard
slug: openssf-scorecard
rank: 34
website: https://scorecard.dev
description: Automated checks that score open-source projects on security practices such as branch protection, pinned dependencies, and signed releases.
tool_type: security
pricing: free
open_source: true
license: Apache-2.0
github: ossf/scorecard
logo: https://github.com/ossf.png?size=96
docs_url: https://github.com/ossf/scorecard#readme
categories: [security, version-control]
tags: [supply-chain, open-source, security-posture, ossf, github]
platforms: [linux, macos, windows]
company: OpenSSF
languages: [go]
language: go
features:
  - Over a dozen automated checks
  - Public scores for popular projects
  - CLI and GitHub Action for your own repositories
  - Guidance on fixing weak spots
install: |
  brew install scorecard
---

Scorecard looks at how a project is run: does it require code review, pin its CI actions, publish signed releases, and keep dependencies updated? It turns that into a score you can compare before adopting a library.

Scores are a signal, not a guarantee, and small solo projects may score low despite being careful. Running it on your own repositories gives a practical checklist for hardening.
