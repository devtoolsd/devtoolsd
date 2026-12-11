---
name: Playwright MCP
slug: playwright-mcp
rank: 70
website: https://github.com/microsoft/playwright-mcp
description: Microsoft's MCP server that lets agents drive a real browser through accessibility snapshots instead of screenshots.
tool_type: ai
pricing: free
open_source: true
license: Apache-2.0
github: microsoft/playwright-mcp
logo: https://github.com/microsoft.png?size=96
categories: [mcp, testing]

tags: [mcp, playwright, browser, automation, accessibility]
platforms: [macos, linux, windows]
company: Microsoft
languages: [typescript]
language: typescript
features:
  - Navigate, click, type, and inspect pages through MCP tools
  - Uses structured accessibility snapshots, so no vision model is required
  - Runs Chromium, Firefox, or WebKit
  - Headed and headless modes
install: |
  npx @playwright/mcp@latest
---

Playwright MCP gives an agent hands in a browser. Instead of looking at pixels, it reads a structured snapshot of the page based on the accessibility tree, which is both cheaper and more reliable than sending screenshots to a vision model. The agent can open pages, fill forms, click buttons, and read results.

For developers, it turns "check that the sign-up flow still works" into something an agent can do after making a change, and it is handy for scraping pages that need real interaction. Because it uses Playwright underneath, it works with Chromium, Firefox, and WebKit.

Give it caution with real accounts. A browser agent logged into your email or bank is a bigger risk than one working against a test environment.
