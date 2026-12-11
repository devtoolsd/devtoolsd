---
name: Amp
slug: amp
rank: 62
website: https://ampcode.com
description: Agentic coding tool from the Sourcegraph team, available as a CLI and editor extension with shareable threads.
tool_type: ai
pricing: freemium
open_source: false
docs_url: https://ampcode.com/manual
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, sourcegraph, threads, subagents]
platforms: [macos, linux, windows]
features:
  - CLI and VS Code extension on the same agent
  - Threads you can share with teammates
  - Subagents for search and review
  - Opinionated model selection so you do not pick one yourself
  - AGENTS.md support
install: |
  npm install -g @sourcegraph/amp
---

Amp comes from the group behind Sourcegraph, a company that spent years on code search, and that background shows in how it finds context. It works as a CLI and as an editor extension, with threads that can be shared so a teammate can see exactly what the agent did and why.

One of its more unusual decisions is that it chooses the models for you. Amp's argument is that picking models is a distraction, and that the team can tune the prompts and tools against whatever works best this month. Some people love that, and others want the control back.

It is a commercial product, so it is closed source. Worth a look if you like opinionated tools and care about collaborating on agent sessions, less so if you want to pin a specific model or self-host.
