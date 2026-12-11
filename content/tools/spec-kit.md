---
name: Spec Kit
slug: spec-kit
rank: 56
website: https://github.com/github/spec-kit
description: GitHub's toolkit for spec-driven development, with a CLI that sets up specification, planning, and task steps for AI coding agents.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: github/spec-kit
logo: https://github.com/github.png?size=96
docs_url: https://github.github.io/spec-kit
categories: [ai-coding-agents, productivity]

tags: [spec-driven, agents, planning, workflow, github]
platforms: [macos, linux, windows]
company: GitHub
languages: [python]
language: python
features:
  - specify CLI bootstraps a project for spec-driven work
  - Slash commands for spec, plan, tasks, and implement
  - Works with Claude Code, Copilot, Gemini CLI, Cursor, and others
  - Specs live in the repository as Markdown
install: |
  uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
---

Spec Kit packages a workflow in which you write down what you want before the agent writes code. The `specify` command scaffolds a project, then a set of slash commands guide you from a written specification to a technical plan to a task list and finally implementation. Everything is stored as Markdown in your repo.

It is agent-agnostic. The commands install into Claude Code, Copilot, Cursor, and other tools, so a team can share one process even when people use different editors.

The approach adds overhead that pays off on features with real ambiguity and costs more than it saves on a quick bug fix. It is a lightweight way to try spec-driven development without adopting a new IDE like Kiro.
