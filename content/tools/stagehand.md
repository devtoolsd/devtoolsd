---
name: Stagehand
slug: stagehand
rank: 40
website: https://www.stagehand.dev
description: Browser automation SDK from Browserbase that mixes natural-language actions with Playwright code for reliable AI-driven web tasks.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: browserbase/stagehand
logo: https://github.com/browserbase.png?size=96
docs_url: https://docs.stagehand.dev
categories: [agent-tools, testing]
tags: [browser, automation, playwright, agents, typescript]
platforms: [macos, linux, windows]
company: Browserbase
languages: [typescript]
language: typescript
features:
  - act, extract, and observe primitives driven by prompts
  - Falls back to ordinary Playwright where you want determinism
  - Caches actions to cut cost and latency
  - Runs locally or on Browserbase
install: |
  npm install @browserbasehq/stagehand
---

Stagehand sits in the middle between brittle selectors and fully autonomous browser agents. You write `page.act("click the login button")` where a script would break, and use plain Playwright for the steps you can pin down.

Caching successful actions keeps repeat runs cheap and quick. It is a practical way to automate sites without APIs, though model calls add cost and some nondeterminism, so keep sensitive actions explicit.
