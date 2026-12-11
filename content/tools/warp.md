---
name: Warp
slug: warp
rank: 68
website: https://www.warp.dev
description: Modern terminal built in Rust that groups commands into blocks and includes AI agents for running and fixing commands.
tool_type: cli
pricing: freemium
open_source: false
docs_url: https://docs.warp.dev
categories: [terminals, ai-coding-agents]

tags: [terminal, rust, ai, blocks, agents]
platforms: [macos, linux, windows]
company: Warp
languages: [rust]
language: rust
features:
  - Blocks group each command with its output
  - Text-editor style input with cursor movement and selection
  - Agents that can write and execute commands with your approval
  - Shared workflows and notebooks for teams
install: |
  brew install --cask warp
---

Warp rethinks the terminal as an application instead of a text grid. Each command and its output form a block you can copy, share, or collapse, and the input behaves like a normal text editor, with mouse selection and multi-line editing. It runs fast thanks to GPU rendering.

AI is central to the product. You can ask for a command in plain language, have an agent run multi-step tasks with permission prompts, and use workflows shared across a team.

It requires an account to use, and it is closed source, which puts off some terminal purists. Its input model also differs from traditional shells in ways that can confuse some tools. If you want agent features inside the terminal itself, it is the leading choice, while others prefer to run agents like Claude Code in a classic terminal.
