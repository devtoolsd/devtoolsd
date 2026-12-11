---
name: SWE-agent
slug: swe-agent
rank: 48
website: https://swe-agent.com
description: Princeton and Stanford research agent that resolves GitHub issues, and the project behind the lightweight mini-SWE-agent.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: SWE-agent/SWE-agent
logo: https://github.com/SWE-agent.png?size=96
docs_url: https://swe-agent.com/latest
categories: [ai-coding-agents]

tags: [agent, research, swe-bench, python, issues]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Takes a GitHub issue and attempts to produce a fix
  - Agent-computer interface designed for language models
  - Built to run on SWE-bench
  - mini-SWE-agent variant that fits in a hundred lines of Python
install: |
  pip install sweagent
---

SWE-agent came out of Princeton and Stanford and popularized the idea of an agent-computer interface: a set of commands and output formats designed for a language model, not for a human at a terminal. It was one of the first open agents to resolve a meaningful share of problems on SWE-bench.

The team later released mini-SWE-agent, a deliberately tiny version that relies on plain bash and still scores well, which is a useful reminder of how much comes from the model rather than the scaffolding.

You are more likely to use it for research, evaluation, or learning how agents work than for daily coding. Read the code if you want to understand harness design from first principles.
