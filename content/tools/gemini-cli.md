---
name: Gemini CLI
slug: gemini-cli
rank: 56
website: https://github.com/google-gemini/gemini-cli
description: Google's open-source terminal agent for Gemini models, now being retired in favor of the closed-source Antigravity CLI.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: google-gemini/gemini-cli
logo: https://github.com/google-gemini.png?size=96
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, google, gemini, legacy]
platforms: [macos, linux, windows]
company: Google
features:
  - Terminal agent built around Gemini models and a very large context window
  - Built-in tools for file editing, shell commands, search, and web fetch
  - GEMINI.md context files, extensions, and MCP support
  - Apache-2.0 source that others have forked
install: |
  npm install -g @google/gemini-cli
---

Gemini CLI launched in mid-2025 as Google's open-source take on the terminal coding agent, with a generous free tier that pulled in a lot of first-time users. It handled file edits, shell commands, web fetching, and project context through a GEMINI.md file, and it supported extensions and MCP servers.

In May 2026 Google announced that it would retire Gemini CLI in favor of Antigravity CLI, a closed-source tool, with serving winding down in June. The Apache-2.0 code is still on GitHub, and Qwen Code is one well-known descendant, so the ideas live on even though Google's own hosted path has moved. Open-source contributors were not thrilled about the switch, and it is a useful reminder to check who controls the backend before building a workflow on a tool.

We keep the entry for people who run into the name, and for anyone who wants to read or fork the code. For new work, look at OpenCode, Codex CLI, or Antigravity itself.
