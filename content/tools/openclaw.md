---
name: OpenClaw
slug: openclaw
rank: 70
website: https://openclaw.ai
description: Open-source personal AI agent that runs on your own machine, connects to chat apps, and carries out tasks across your files and services.
tool_type: ai
pricing: free
open_source: true
license: MIT
github: openclaw/openclaw
logo: https://github.com/openclaw.png?size=96
docs_url: https://openclaw.ai
categories: [ai-coding-agents]

tags: [agent, personal-assistant, messaging, self-hosted, pi, automation]
platforms: [macos, linux, windows]
languages: [typescript]
language: typescript
features:
  - Talks to you through messaging apps you already use
  - Runs locally with access to files, the shell, and the browser
  - Built on the Pi agent harness
  - Skills and integrations for calendars, email, and developer tools
  - Works with many model providers
---

OpenClaw is less a coding tool than a general personal agent that happens to be good at code. You message it from a chat app, and it works on your computer, reading files, running commands, controlling a browser, and reporting back. It went from a hobby project to one of the most-starred repositories on GitHub within months, and appears on nearly every 2026 list of agent harnesses.

Under the hood it uses Pi's agent loop, adding the channels, memory, and skills that turn a coding harness into an assistant. Because it keeps running and can act on your behalf, people use it for things like triaging email, managing tasks, and monitoring deployments.

That power is the risk. An always-on agent with access to your accounts and files can be tricked by hostile content, such as a malicious email or web page. Run it on a separate machine or account, limit what it can touch, and read the security guidance before connecting anything valuable.
