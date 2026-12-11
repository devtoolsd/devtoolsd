---
name: Bun
slug: bun
rank: 80
website: https://bun.sh
description: Fast all-in-one JavaScript runtime, package manager, bundler, and test runner built on JavaScriptCore, now owned by Anthropic.
tool_type: runtime
pricing: free
open_source: true
license: MIT
github: oven-sh/bun
logo: https://github.com/oven-sh.png?size=96
docs_url: https://bun.sh/docs
categories: [build-tools, package-managers]

tags: [javascript, typescript, runtime, bundler, zig, anthropic]
platforms: [macos, linux, windows]
company: Anthropic
languages: [zig, typescript]
language: zig
features:
  - Runs JavaScript and TypeScript directly
  - bun install is much faster than npm in many projects
  - Built-in bundler, test runner, and SQLite driver
  - Node.js compatibility layer
  - Single self-contained binary
install: |
  curl -fsSL https://bun.sh/install | bash
---

Bun tries to replace several tools at once. It is a runtime, a package manager, a bundler, and a test runner in one binary written mostly in Zig, using Safari's JavaScriptCore engine instead of V8. Starting a script or installing packages is often visibly faster than with Node and npm, and it includes conveniences like a built-in SQLite driver and a fast HTTP server.

In December 2025 Anthropic announced it was acquiring Bun, which powers Claude Code's native distribution, and said the project would remain open source under the MIT license. Time will tell how that shapes the roadmap, but the team has said it is committed to continued development.

Node compatibility is good but not perfect, so test your dependencies before switching a production service. Many people use Bun just as a quick package manager or script runner while keeping Node elsewhere.
