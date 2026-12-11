---
name: Zed
slug: zed
rank: 82
website: https://zed.dev
description: High-performance code editor written in Rust by the creators of Atom and Tree-sitter, with built-in collaboration and AI agents.
tool_type: editor
pricing: freemium
open_source: true
license: GPL-3.0-or-later
github: zed-industries/zed
logo: https://github.com/zed-industries.png?size=96
docs_url: https://zed.dev/docs
categories: [editors-ides, ai-ides]

tags: [editor, rust, gpu, collaboration, ai, acp]
platforms: [macos, linux, windows]
company: Zed Industries
languages: [rust]
language: rust
features:
  - GPU-accelerated rendering with very low latency
  - Multiplayer editing and shared projects
  - Agent panel that works with Claude Code, Codex, Gemini CLI, and others over ACP
  - Built-in language server, Tree-sitter, and debugger support
  - Vim mode and extensions
install: |
  brew install --cask zed
---

Zed is what happens when the team that built Atom decides to do it again, but in Rust and with performance as the first requirement. It starts instantly, scrolls without stutter on huge files, and renders through the GPU. Many developers who find VS Code heavy switch for that alone.

Collaboration is built in, so you can share a project and edit together in real time. It also leans into AI, with an agent panel, inline edits, and the Agent Client Protocol that lets outside agents like Claude Code and Codex run inside the editor.

The extension ecosystem is far smaller than VS Code's, and some language and debugging features are still catching up. It is open source, with the editor under GPL. If you want speed and a modern feel and can live without a particular extension, it is worth trying.
