---
name: gptme
slug: gptme
rank: 34
website: https://gptme.org
description: Personal AI assistant in your terminal that can run shell commands, edit files, browse the web, and use tools, with a small codebase.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: gptme/gptme
logo: https://github.com/gptme.png?size=96
docs_url: https://gptme.org/docs
categories: [ai-coding-agents]
tags: [agent, terminal, python, local, cli]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Chat interface in the terminal with tool use
  - Runs shell, Python, and file edits with confirmation
  - Works with hosted and local models
  - Extensible with custom tools
install: |
  pipx install gptme
---

gptme is one of the earlier terminal agents and has stayed deliberately small. You chat, and it can run commands, write and patch files, and read web pages, asking before it acts. It works with several model providers and local models.

Because it is smaller and simpler than the big harnesses, it is also easy to read and hack on. It lacks the polish and ecosystem of Claude Code or OpenCode, so it suits tinkerers.
