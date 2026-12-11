---
name: Aider
slug: aider
rank: 76
website: https://aider.chat
description: Terminal pair programmer that edits files in your git repo and commits each change, working with almost any LLM.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: Aider-AI/aider
docs_url: https://aider.chat/docs/
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, git, python, pair-programming]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Edits files in place and creates a git commit for every change
  - Repository map gives the model a compact view of the whole codebase
  - Works with hosted and local models from many providers
  - Lint and test commands run after each edit, with automatic fixes
  - Voice input and image or URL context
install: |
  python -m pip install aider-install
  aider-install
---

Aider was one of the first tools to show that a model could edit real files in a real repo and leave a clean git history behind. Paul Gauthier built it around a simple loop: you add files to the chat, ask for a change, and Aider applies the edit and commits it with a readable message. If you do not like the result, `/undo` rolls it back. That tight, reviewable rhythm is still its best feature.

Its repo map was also ahead of its time. Instead of stuffing whole files into the prompt, it gives the model a compact outline of symbols across the project, so it can reason about code it has not opened.

Be aware that Aider is in maintenance mode. The last feature release, 0.86, landed in August 2025, with only a patch release in early 2026. It still works and still gets small updates, but the newest agent features you see in Claude Code or OpenCode are not here. It suits people who like a small, predictable tool and a git-first workflow.
