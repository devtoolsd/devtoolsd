---
name: Pi
slug: pi
rank: 66
website: https://pi.dev
description: Minimal, extensible terminal coding agent and toolkit by Mario Zechner, built from four primitives and the harness underneath OpenClaw.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: earendil-works/pi
logo: https://github.com/earendil-works.png?size=96
docs_url: https://pi.dev
categories: [ai-coding-agents, cli-utilities]

tags: [agent, terminal, minimal, extensible, typescript, harness]
platforms: [macos, linux, windows]
languages: [typescript]
language: typescript
features:
  - Tiny core with read, write, edit, and bash tools and a short system prompt
  - Unified LLM API across many providers
  - Extensions, skills, and prompt templates you add yourself
  - Reusable agent loop and TUI packages for building your own agent
install: |
  npm install -g @earendil-works/pi-coding-agent
---

Pi takes the opposite approach from the feature-heavy agents. Mario Zechner, the creator of libGDX, built it around a deliberately small core: an agent loop, four tools for reading, writing, editing, and running shell commands, and a very short system prompt. Everything else, from sub-agents to plan modes, is something you add through extensions and skills if you want it.

That minimalism is the point. Armin Ronacher and others have written about preferring it because you can understand the whole thing and bend it to your workflow, and the packages inside the repository, covering the model API, agent loop, and terminal UI, are meant to be reused. It is the engine under OpenClaw, which brought it to a much wider audience.

It does not ship a permission system, so it runs with whatever access your user account has. Run it in a container or sandbox if you care about boundaries. It suits people who like to build their own tools, and it is the opposite of a turnkey experience.
