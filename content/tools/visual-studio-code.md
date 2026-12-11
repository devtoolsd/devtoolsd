---
name: Visual Studio Code
slug: visual-studio-code
rank: 99
website: https://code.visualstudio.com
description: Free, open-source code editor from Microsoft with extensions, debugging, Git integration, and built-in AI assistance.
tool_type: editor
pricing: free
open_source: true
license: MIT
github: microsoft/vscode
logo: https://upload.wikimedia.org/wikipedia/commons/9/9a/Visual_Studio_Code_1.35_icon.svg
docs_url: https://code.visualstudio.com/docs
categories: [editors-ides]
tags: [editor, typescript, intellisense, debugging, extensions, electron]
platforms: [windows, macos, linux, web]
languages: [typescript, javascript]
language: typescript
company: Microsoft
featured: true
features:
  - IntelliSense, refactoring, and a built-in debugger for many languages
  - Extension marketplace with tens of thousands of extensions
  - Integrated terminal and Git support
  - Remote development over SSH, containers, and WSL
  - GitHub Copilot chat and agent mode, with support for other AI extensions
  - Runs in the browser as vscode.dev
install: |
  brew install --cask visual-studio-code
  # or download from code.visualstudio.com
---

VS Code is the editor most developers have open. It started in 2015 as a lightweight alternative to full IDEs and grew into the default through a combination of speed, a friendly interface, and an extension system that covers nearly every language and tool. Stack Overflow's survey keeps it at the top of editor rankings by a wide margin.

Its architecture is also what everyone else copies. Language servers and debug adapters turned editor features into reusable services, and many AI editors, including Cursor, Windsurf, Kiro, and Google Antigravity, are forks of its open-source core. Microsoft's own build adds a proprietary marketplace and telemetry, while community builds such as VSCodium use the open registry.

For most projects you can start with the defaults, install the extensions for your language, and add Remote Development when you move to containers or servers. If you want deeper refactoring in one language, a JetBrains IDE may fit better, and if you want raw speed, look at Zed.
