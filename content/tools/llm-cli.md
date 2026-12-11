---
name: LLM
slug: llm-cli
rank: 48
website: https://llm.datasette.io
description: Command-line tool and Python library by Simon Willison for running prompts against many models, with plugins and a SQLite log.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: simonw/llm
docs_url: https://llm.datasette.io
categories: [cli-utilities, llm-platforms]
tags: [cli, python, prompts, sqlite, plugins]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Run prompts from the shell and pipe in other commands
  - Plugins for OpenAI, Anthropic, Gemini, Ollama, and local models
  - Every prompt and response logged to SQLite
  - Embeddings, templates, and tool use
install: |
  brew install llm
  # or
  pipx install llm
---

`llm` makes language models behave like any other Unix tool. You can pipe a file in, ask for a summary, and pipe the output on, switching models by name. Every prompt and response goes into a local SQLite database, so your experiments can be searched later with Datasette.

A plugin system covers hosted providers and local runtimes, and recent versions support tools and fragments. It is a great way to script small AI tasks. For long coding sessions you will want a full agent harness instead.
