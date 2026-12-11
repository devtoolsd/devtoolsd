---
name: Semgrep
slug: semgrep
rank: 66
website: https://semgrep.dev
description: Fast static analysis tool with rules that look like the code they match, used for security checks and custom lint rules.
tool_type: security
pricing: freemium
open_source: true
license: LGPL-2.1
github: semgrep/semgrep
logo: https://github.com/semgrep.png?size=96
docs_url: https://semgrep.dev/docs
categories: [security, code-quality]

tags: [sast, static-analysis, rules, security, ocaml]
platforms: [linux, macos, windows]
company: Semgrep
languages: [ocaml, python]
language: ocaml
features:
  - Rules written in patterns resembling source code
  - Supports dozens of languages
  - Community rule registry
  - Runs in CI and editors
install: |
  brew install semgrep
---

Semgrep lets you write a security or style rule by showing the code you want to find. A pattern such as `eval($X)` matches any call regardless of formatting, and metavariables capture parts to reuse in messages. That makes custom rules easy for engineers who are not security specialists.

A registry of community and commercial rules covers common frameworks, and scans run quickly enough for pull requests. Paid tiers add cross-file analysis, secrets detection, and supply chain checks.

The engine is open source, but the best rule sets are under separate licenses, so check the terms. Like all static analysis, it finds patterns, not every vulnerability. It works well as one layer alongside tests and code review.
