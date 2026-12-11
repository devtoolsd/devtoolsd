---
name: OpenHands
slug: openhands
rank: 80
website: https://openhands.dev
description: Open-source platform for AI software agents that write code, run it in a sandbox, and open pull requests.
tool_type: ai
pricing: freemium
open_source: true
license: MIT
github: OpenHands/OpenHands
logo: https://github.com/OpenHands.png?size=96
docs_url: https://docs.openhands.dev
categories: [ai-coding-agents]

tags: [agent, sandbox, docker, python, swe-bench, open-source]
platforms: [macos, linux, windows]
languages: [python]
language: python
company: OpenHands
features:
  - Agents run inside an isolated Docker sandbox
  - Web GUI, CLI, and a Python SDK for building your own agents
  - Works with Claude, GPT, open-weight models, and others
  - GitHub and GitLab integrations for issue-to-PR flows
  - Hosted cloud option and self-hosting
install: |
  uv tool install openhands --python 3.12
---

OpenHands began as OpenDevin, an open-source reaction to the first wave of autonomous software engineer demos. It has since become one of the most active projects in the space and a common baseline in agent research. The idea is straightforward: give an agent its own sandboxed machine with a shell, an editor, and a browser, then let it work on a task while you watch or walk away.

The platform has several faces. There is a local web GUI, a CLI, a Python SDK for composing your own agents, and a hosted cloud version that plugs into GitHub and GitLab so you can assign an issue and receive a pull request.

It is heavier than a terminal-only tool because of the container setup, and results vary a lot with the model you choose. In return you get isolation, transparency, and the freedom to run it entirely on your own infrastructure. A good pick for teams that want autonomous agents without sending code to a closed vendor.
