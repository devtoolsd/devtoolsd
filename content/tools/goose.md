---
name: goose
slug: goose
rank: 78
website: https://goose-docs.ai
description: Open-source, extensible AI agent from Block, written in Rust and now hosted by the Linux Foundation's Agentic AI Foundation.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: aaif-goose/goose
docs_url: https://goose-docs.ai
categories: [ai-coding-agents, cli-utilities]

tags: [agent, rust, mcp, extensions, desktop, open-source]
platforms: [macos, linux, windows]
company: Block
languages: [rust]
language: rust
features:
  - Desktop app and command-line interface backed by the same agent
  - Extensions built on the Model Context Protocol
  - Works with many LLM providers, including local ones
  - "Recipes: shareable, repeatable agent workflows"
  - Runs on your machine, not a hosted service
install: |
  brew install block-goose-cli
---

goose started inside Block as an internal agent and went open source in early 2025. It is a general-purpose agent rather than a coding-only one: it can edit code, but it can also run shell commands, drive a browser, and talk to anything that exposes an MCP server. The extension system is the core idea, and Block was an early adopter of the protocol.

In December 2025 the project was contributed to the Agentic AI Foundation at the Linux Foundation, alongside MCP and AGENTS.md, which gives it neutral governance. You get both a desktop app and a CLI, and recipes let you save a workflow and hand it to a teammate.

It is a good fit when your tasks go beyond a single repo, such as triaging tickets, moving data around, or automating chores that touch several systems. For pure code editing, a more specialized harness may feel sharper.
