---
name: Qodo
slug: qodo
rank: 46
website: https://www.qodo.ai
description: AI code quality platform, formerly CodiumAI, offering test generation, IDE assistance, and the open-source PR-Agent for pull request review.
tool_type: ai
pricing: freemium
open_source: false
github: The-PR-Agent/pr-agent
logo: https://github.com/qodo-ai.png?size=96
docs_url: https://docs.qodo.ai
categories: [ai-code-review, testing]
tags: [code-review, test-generation, pull-requests, quality]
platforms: [web, macos, windows, linux]
company: Qodo
languages: [python]
language: python
features:
  - Generates unit tests from existing code
  - Reviews pull requests and suggests improvements
  - IDE plugins and a CLI
  - PR-Agent open-source engine
install: |
  pip install pr-agent
---

Qodo emphasizes tests and review over pure code generation. Its tools write test cases for functions, flag risky changes in pull requests, and check suggestions against your repository's conventions. PR-Agent, the open-source review bot it started, now lives in its own community organization and can run in your own CI.

Automated tests that merely mirror the current behavior can lock in bugs, so read generated tests rather than trusting coverage numbers. It is a good complement to a general assistant.
