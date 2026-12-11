---
name: Promptfoo
slug: promptfoo
rank: 66
website: https://www.promptfoo.dev
description: CLI and library for testing prompts, comparing models, and red-teaming LLM applications from simple config files.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: promptfoo/promptfoo
logo: https://github.com/promptfoo.png?size=96
docs_url: https://www.promptfoo.dev/docs
categories: [llm-observability, testing]

tags: [llm, evals, red-teaming, prompts, ci, security]
platforms: [macos, linux, windows]
languages: [typescript]
language: typescript
features:
  - Declarative test cases in YAML with assertions
  - Side-by-side comparison across models and prompts
  - Red-team scans for prompt injection and jailbreaks
  - Runs in CI and produces a shareable report
install: |
  npx promptfoo@latest init
---

Promptfoo treats prompts like code that deserves tests. You write a config listing prompts, models, and test cases with assertions, run one command, and get a matrix showing which combinations pass. It is quick to adopt because nothing needs to be hosted.

It also includes red-teaming tools that probe an application for prompt injection, data leaks, and unsafe behavior, which is useful for security reviews. Results can run in CI so a pull request that degrades quality gets caught.

Assertions based on an LLM judge are only as trustworthy as the judge, so keep some deterministic checks too. For teams moving past vibes-based testing, it is one of the lowest-effort ways to start.
