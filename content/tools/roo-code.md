---
name: Roo Code
slug: roo-code
rank: 22
website: https://github.com/RooCodeInc/Roo-Code
description: Cline-derived VS Code agent with specialized modes, discontinued in May 2026 when the team moved to the Roomote cloud agent.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: RooCodeInc/Roo-Code
logo: https://github.com/RooCodeInc.png?size=96
categories: [ai-coding-agents, editors-ides]

tags: [agent, vscode, modes, cline-fork, discontinued]
platforms: [macos, linux, windows]
features:
  - Custom modes with their own prompts and tool permissions
  - Orchestrator mode that handed subtasks to other modes
  - Bring your own API key
  - Apache-2.0 source that forks can build on
---

Roo Code started in late 2024 as a fork of Cline and quickly went its own way. Its main contribution was modes. Instead of one general agent, you picked or defined a mode, such as Architect for planning, Code for implementation, or Debug for hunting a bug, and each carried its own instructions and tool permissions. The orchestrator mode split a big task into subtasks and handed each to the right mode, and the extension reached millions of installs.

The team announced on April 21, 2026 that they were ending the VS Code extension and their cloud services on May 15, arguing that autonomous agents outside the editor are where the work is heading. Their new project, Roomote, is a self-hostable cloud agent that takes jobs from tools like Slack, GitHub, and Linear and returns reviewable pull requests. The old roocode.com address now redirects to it.

We keep this entry because plenty of people still run into the name and the Apache-2.0 code remains available to fork. For new work, Cline is the closest living relative, and Kilo Code publishes a migration guide for people moving over.
