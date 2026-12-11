---
name: Continue
slug: continue
rank: 60
website: https://continue.dev
description: Open-source AI code assistant for VS Code and JetBrains, with configurable models, context providers, and a CLI for CI checks.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: continuedev/continue
logo: https://github.com/continuedev.png?size=96
docs_url: https://docs.continue.dev
categories: [ai-coding-agents, editors-ides]

tags: [assistant, vscode, jetbrains, open-source, local-models]
platforms: [macos, linux, windows]
languages: [typescript]
language: typescript
features:
  - Chat, edit, and autocomplete in VS Code and JetBrains
  - Works with hosted and local models
  - Config files for models, rules, and context providers
  - CLI that runs AI checks on pull requests
install: |
  # VS Code or JetBrains: install the "Continue" extension
---

Continue is one of the oldest open-source answers to Copilot. It runs in VS Code and JetBrains, supports chat, inline edits, and autocomplete, and lets you choose any model, including local ones through Ollama. Teams that cannot send code to a third-party service often end up here.

More recently the project has leaned into continuous AI, using a CLI to run agent checks on pull requests so a failed rule shows up as a CI result, not as a chat message.

It is highly configurable, which is both the appeal and the cost. Expect to spend a little time setting up models and context providers, and expect a smaller feature set than the biggest commercial tools. A solid choice for privacy-minded or self-hosting teams.
