---
name: lychee
slug: lychee
rank: 30
website: https://lychee.cli.rs
description: Fast link checker written in Rust that finds broken URLs in Markdown, HTML, and plain text files, with a GitHub Action.
tool_type: cli
pricing: free
open_source: true
license: Apache-2.0 OR MIT
github: lycheeverse/lychee
logo: https://github.com/lycheeverse.png?size=96
docs_url: https://lychee.cli.rs
categories: [documentation, cli-utilities]
tags: [links, checker, rust, markdown, ci]
platforms: [macos, linux, windows]
languages: [rust]
language: rust
features:
  - Checks thousands of links concurrently
  - Handles Markdown, HTML, and reStructuredText
  - Caching and rate limit handling
  - Official GitHub Action
install: |
  brew install lychee
---

Links rot, and documentation that points nowhere is frustrating. lychee crawls your files, requests every URL, and reports the ones that fail, much faster than older checkers.

Run it on a schedule, not on every pull request, since external sites flake. Some servers reject automated requests, so you may need an allowlist, the same issue every link check meets.
