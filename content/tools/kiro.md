---
name: Kiro
slug: kiro
rank: 68
website: https://kiro.dev
description: AWS's spec-driven agentic IDE that turns prompts into requirements, designs, and task lists before writing code.
tool_type: ai
pricing: freemium
open_source: false
docs_url: https://kiro.dev/docs
categories: [ai-ides, editors-ides]

tags: [ide, spec-driven, agent, aws, hooks, steering]
platforms: [macos, linux, windows]
company: Amazon Web Services
features:
  - "Spec workflow: requirements, design, then a task list"
  - Steering files that encode project conventions
  - Agent hooks that react to file events
  - Built on Code OSS, so VS Code extensions work
  - CLI for terminal use
install: |
  # download from kiro.dev
---

Kiro takes a different approach from most AI editors. Instead of jumping straight to code, it asks the agent to write requirements in EARS notation, then a design, then a list of implementation tasks, and only then start building. The spec files live in your repo, so they act as documentation you can review and edit.

Steering files record how your project works, and hooks trigger agent actions when files change, such as updating tests when a component is saved. Because it builds on Code OSS, VS Code extensions mostly work.

The spec-first flow adds ceremony for small fixes, and it shines on features where you would otherwise lose track of intent. It is credit-based, with a free tier. Spec-driven development has spread to other tools since, which says something about the idea.
