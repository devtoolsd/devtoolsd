---
name: Language Server Protocol
slug: language-server-protocol
rank: 70
website: https://microsoft.github.io/language-server-protocol
description: Open protocol that lets editors talk to language servers for completion, diagnostics, and navigation, so one server serves many editors.
tool_type: build
pricing: free
open_source: true
license: MIT
github: microsoft/language-server-protocol
logo: https://github.com/microsoft.png?size=96
docs_url: https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification
categories: [editors-ides, build-tools]
tags: [protocol, editors, language-server, ide, json-rpc]
platforms: [windows, macos, linux]
company: Microsoft
languages: [typescript]
language: typescript
features:
  - JSON-RPC messages for completion, hover, and go-to-definition
  - Clients in VS Code, Neovim, Zed, Emacs, and more
  - Servers for nearly every language
  - Diagnostics and code actions
---

Before LSP, every editor needed its own plugin for every language, an M by N problem. Microsoft introduced the protocol with VS Code in 2016 so that one server per language works with every compatible editor.

It is the reason Neovim, Helix, and Zed offer IDE-like features. The Agent Client Protocol and MCP borrowed the same idea of standardizing a connection. Quality still depends on the individual server, such as rust-analyzer, gopls, or Pyright.
