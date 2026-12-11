---
name: CodeQL
slug: codeql
rank: 62
website: https://codeql.github.com
description: GitHub's semantic code analysis engine that treats code as data and finds vulnerabilities with queries, free for open-source repositories.
tool_type: security
pricing: freemium
open_source: false
github: github/codeql
logo: https://github.com/github.png?size=96
docs_url: https://codeql.github.com/docs
categories: [security, code-quality]
tags: [sast, static-analysis, github, queries, vulnerabilities]
platforms: [linux, macos, windows]
company: GitHub
languages: [cpp]
language: cpp
features:
  - Builds a database of your code and queries it
  - Standard query packs for many languages
  - Powers GitHub code scanning
  - Custom queries in a declarative language
---

CodeQL extracts a relational database from your source code and runs queries over it, so rules can follow data from an untrusted source to a dangerous sink across many functions. GitHub uses it for code scanning, and security researchers write queries to hunt for variants of known bugs.

The query packs are open source, while the engine is free for public repositories and part of paid GitHub plans otherwise. It has a learning curve for writing your own queries. Semgrep offers a lighter alternative.
