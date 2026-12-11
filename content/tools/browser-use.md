---
name: Browser Use
slug: browser-use
rank: 62
website: https://browser-use.com
description: Python library that lets AI agents control a web browser, with a cloud option for scaled automation.
tool_type: ai
pricing: freemium
open_source: true
license: MIT
github: browser-use/browser-use
logo: https://github.com/browser-use.png?size=96
docs_url: https://docs.browser-use.com
categories: [agent-tools]

tags: [browser, agents, automation, playwright, python]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Agent that sees and operates web pages through Playwright
  - Works with many model providers
  - Custom actions and structured output
  - Hosted browsers for production runs
install: |
  pip install browser-use
---

Browser Use wraps Playwright so a language model can navigate real websites: click, type, scroll, extract data, and complete multi-step tasks. You describe the task in plain language and pass in a model, and the agent decides what to do on each page.

It is popular for form filling, research, and scraping sites that lack an API. A hosted cloud option handles browser infrastructure and anti-bot problems for production use.

Browser agents are slower and less reliable than conventional scripts, so use them when the site changes often or the task is truly open-ended. For a stable page, a Playwright script will be faster and cheaper, and you can always use the agent to help write it.
