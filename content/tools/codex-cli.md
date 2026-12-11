---
name: Codex CLI
slug: codex-cli
rank: 95
website: https://developers.openai.com/codex/cli
description: OpenAI's open-source coding agent for the terminal, written in Rust and built around sandboxed command execution.
tool_type: ai
pricing: freemium
open_source: true
license: Apache-2.0
github: openai/codex
logo: https://github.com/openai.png?size=96
docs_url: https://developers.openai.com/codex
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, openai, rust, sandbox, agents-md]
platforms: [macos, linux, windows]
company: OpenAI
features:
  - Interactive terminal UI and a non-interactive exec mode for scripts
  - Sandboxed execution with read-only, workspace-write, and full-access modes
  - Approval policies that decide when the agent must ask first
  - Reads AGENTS.md files for project instructions
  - MCP client support for external tools
  - Sign in with a ChatGPT account or use an API key
install: |
  npm install -g @openai/codex
  # or
  brew install --cask codex
---

Codex CLI is OpenAI's answer to the terminal agent. It runs locally against your working directory, reads and edits files, and executes shell commands. Unlike most of its peers it is open source under Apache-2.0, and the core is written in Rust, which keeps startup fast and the install small.

The part worth paying attention to is the sandbox. Commands run in a restricted environment by default, with network access off and writes limited to the workspace, and you choose how often it has to ask before stepping outside that box. That makes unattended runs less nerve-racking than they are with tools that rely on prompts alone.

You sign in with a ChatGPT plan or an API key, and it is clearly tuned for OpenAI's models. It also ties into Codex cloud tasks and the IDE extension, so you can start something in the terminal and pick it up elsewhere. If you already live in the OpenAI ecosystem it is an easy yes.
