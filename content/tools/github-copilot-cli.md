---
name: GitHub Copilot CLI
slug: github-copilot-cli
rank: 82
website: https://github.com/features/copilot/cli
description: GitHub's terminal coding agent, generally available since February 2026 and included in Copilot plans.
tool_type: ai
pricing: freemium
open_source: false
github: github/copilot-cli
logo: https://github.com/github.png?size=96
docs_url: https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, github, copilot, mcp]
platforms: [macos, linux, windows]
company: GitHub
features:
  - Agentic terminal sessions that can edit files and run commands
  - Reads your repositories, issues, and pull requests through GitHub integration
  - Choice of several underlying models
  - MCP server support and custom agents
  - Included with every Copilot plan
install: |
  npm install -g @github/copilot
---

GitHub Copilot CLI is the terminal agent from the people who host your code. It reached general availability on February 25, 2026, and works like its peers: describe a task, watch it plan and edit, approve the commands it wants to run. Where it differs is the GitHub wiring. It can pull context from issues and pull requests, open a PR when it finishes, and respects the same organization policies as the rest of Copilot.

For teams that already pay for Copilot there is no new vendor to approve, which is often the real deciding factor in a company. Usage is metered through the same credit system as other Copilot features, so heavy agent sessions can eat into an allowance faster than you expect.

It is closed source, though the repository hosts releases and issues. If you want the broadest model choice and the least friction inside GitHub, it is a reasonable pick. If you want to hack on the agent, use an open-source harness.
