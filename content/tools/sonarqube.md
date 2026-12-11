---
name: SonarQube
slug: sonarqube
rank: 72
website: https://www.sonarsource.com/products/sonarqube
description: Static analysis platform that finds bugs, code smells, and security vulnerabilities and tracks quality over time.
tool_type: security
pricing: freemium
open_source: true
license: LGPL-3.0 (Community Build)
github: SonarSource/sonarqube
logo: https://github.com/SonarSource.png?size=96
docs_url: https://docs.sonarsource.com/sonarqube
categories: [code-quality, security]

tags: [static-analysis, code-quality, security, ci, java]
platforms: [linux, windows, macos]
company: SonarSource
languages: [java]
language: java
features:
  - Analyzes dozens of languages
  - Quality gates that block merges below a threshold
  - Security hotspots and vulnerability rules
  - Integrates with GitHub, GitLab, and Azure DevOps
install: |
  docker run -d --name sonarqube -p 9000:9000 sonarqube:community
---

SonarQube scans your code on each commit or pull request and reports bugs, code smells, duplication, coverage, and security issues, scored against a quality gate. Seeing the trend on a dashboard helps teams notice when technical debt grows faster than they expected.

It supports a long list of languages, and IDE plugins under the SonarLint name show the same findings as you type. The community build is free, with paid editions adding branch analysis and more languages.

Static analysis produces false positives, and chasing every rule wastes time, so tune the quality profile to what your team cares about. The platform also positions itself for reviewing AI-generated code, where automated checks matter more.
