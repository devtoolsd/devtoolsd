---
name: Google Antigravity
slug: antigravity
rank: 80
website: https://antigravity.google
description: Google's agent-first development platform, with an IDE, desktop app, the closed-source agy CLI, and a Python SDK.
tool_type: ai
pricing: freemium
open_source: false
categories: [ai-ides, ai-coding-agents]

tags: [agent, ide, google, gemini, multi-agent]
platforms: [macos, linux, windows]
company: Google
features:
  - VS Code-based IDE with an agent manager for running several agents at once
  - agy command-line interface that replaces Gemini CLI
  - Agent skills, hooks, and subagents carried over from the Gemini CLI era
  - Python SDK for building on the same agent runtime
install: |
  # download the installer for your OS from antigravity.google
---

Antigravity started in late 2025 as a VS Code fork where agents were the main character and the editor was a supporting one. At Google I/O in May 2026 it grew into a family: the IDE, a standalone desktop app, a Go-based CLI invoked as agy, and a Python SDK. The pitch is that you supervise several agents working in parallel and review their output as artifacts rather than watching every keystroke.

It is Google's bet on the same ground Cursor, Windsurf, and Kiro are fighting over, with the Gemini models as the home advantage. The CLI replaced Gemini CLI, and Google says skills, hooks, subagents, and extensions carry over, though not with full parity at launch.

The catch is openness. Unlike the tool it replaced, Antigravity is not open source, and that matters to a lot of developers. If you are already deep in Google Cloud and Gemini, it deserves a trial. If you want to inspect or fork your agent, it is the wrong place to look.
