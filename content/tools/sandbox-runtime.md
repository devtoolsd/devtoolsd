---
name: Sandbox Runtime
slug: sandbox-runtime
rank: 36
website: https://github.com/anthropics/sandbox-runtime
description: Lightweight OS-level sandbox from Anthropic that restricts the file and network access of processes, used to contain coding agents.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: anthropics/sandbox-runtime
logo: https://github.com/anthropics.png?size=96
company: Anthropic
categories: [agent-tools, security]
tags: [sandbox, security, agents, isolation, bubblewrap]
platforms: [macos, linux]
languages: [typescript]
language: typescript
features:
  - Restricts filesystem reads and writes by allowlist
  - Network access controlled through a proxy with domain rules
  - Uses sandbox-exec on macOS and bubblewrap on Linux
  - No container required
install: |
  npm install -g @anthropic-ai/sandbox-runtime
---

Giving an agent a shell is risky, and approval prompts alone wear people down. Sandbox Runtime wraps a process using the operating system's own isolation features, so commands can only touch folders and hosts you allow. It is the mechanism behind the sandbox option in Claude Code, and anyone can use it on other programs.

It is lighter than a container or virtual machine and quick to start. It reduces the blast radius of mistakes and prompt injection but is not a perfect boundary, so keep secrets out of the sandboxed environment.
