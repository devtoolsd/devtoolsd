---
name: Terminal-Bench
slug: terminal-bench
rank: 42
website: https://www.tbench.ai
description: Benchmark and harness that measures how well AI agents complete realistic tasks in a command-line environment.
tool_type: testing
pricing: free
open_source: true
license: Apache-2.0
github: harbor-framework/terminal-bench
logo: https://github.com/harbor-framework.png?size=96
docs_url: https://www.tbench.ai/docs
categories: [llm-observability, testing]

tags: [benchmark, agents, terminal, evals, cli]
platforms: [linux, macos]
languages: [python]
language: python
features:
  - Tasks such as building software, training models, and configuring servers
  - Containerized environments with automated checks
  - Adapters for many agents, including Claude Code, Codex CLI, and OpenHands
  - Public leaderboard
---

Terminal-Bench tests agents in the place where a lot of real engineering happens: a shell. Tasks include compiling a project from source, repairing a broken environment, and running a data pipeline, each inside a container with a script that decides pass or fail.

The tasks run through Harbor, a separate open-source harness from the same group. Because the harness is separate from the model, the leaderboard compares agent and model combinations, which makes it useful for understanding how much a given tool contributes beyond the underlying LLM.

Like any benchmark it only covers the tasks someone wrote, so a high score does not guarantee good behavior on your codebase. It is helpful when you want a rough comparison between harnesses, and the task definitions are good reading for anyone building one.
