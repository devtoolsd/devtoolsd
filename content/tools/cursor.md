---
name: Cursor
slug: cursor
rank: 94
website: https://cursor.com
description: AI-first code editor built on VS Code, with tab completion, an agent mode, and background agents.
tool_type: ai
pricing: freemium
open_source: false
docs_url: https://cursor.com/docs
categories: [ai-ides, editors-ides]

tags: [ide, vscode-fork, agent, autocomplete, anysphere]
platforms: [macos, linux, windows]
company: Anysphere
features:
  - Tab completion that predicts multi-line edits and your next cursor position
  - Agent mode that plans, edits, and runs commands across the project
  - Background agents running in the cloud
  - Rules files and codebase indexing for project context
  - Imports VS Code settings and extensions
install: |
  # download from cursor.com
---

Cursor is the AI editor that made "VS Code, but with a model in the loop" a category. Because it is a fork, your extensions, themes, and keybindings come with you, and the learning curve is mostly about the new features. Its Tab model is the standout: it predicts not just the next token but your next edit, and sometimes where you will jump after it.

Agent mode handles larger tasks, planning changes across files, running terminal commands, and iterating on errors. Background agents move that work to the cloud so you can queue several jobs and review them later. Rules files and indexing keep the model aligned with your conventions.

It is closed source and subscription-based, and the forked editor can lag behind upstream VS Code releases. For many developers it is still the most comfortable way to work with AI daily. If you want a terminal-first workflow, consider Claude Code or Codex CLI alongside it, which plenty of people do.
