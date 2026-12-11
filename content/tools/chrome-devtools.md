---
name: Chrome DevTools
slug: chrome-devtools
rank: 80
website: https://developer.chrome.com/docs/devtools
description: Built-in browser tools for inspecting the DOM, debugging JavaScript, profiling performance, and analyzing network requests.
tool_type: editor
pricing: free
open_source: true
license: BSD-3-Clause
github: ChromeDevTools/devtools-frontend
logo: https://github.com/ChromeDevTools.png?size=96
docs_url: https://developer.chrome.com/docs/devtools
categories: [testing, editors-ides]
tags: [browser, debugging, performance, dom, network]
platforms: [windows, macos, linux]
company: Google
languages: [typescript]
language: typescript
features:
  - Elements, Console, Sources, and Network panels
  - Performance and memory profilers
  - Lighthouse audits and device emulation
  - MCP server for AI agents to debug pages
---

Every web developer lives in DevTools. You inspect and edit CSS live, set breakpoints in JavaScript, watch requests in the Network panel, and record performance traces to find slow frames. The tools are built into Chrome, and the protocol behind them is also used by Puppeteer and Playwright.

Recent versions include AI assistance for explaining styles and errors, and an official MCP server that lets coding agents drive the browser and inspect pages. Firefox and Safari have their own tools, which are worth knowing when you debug cross-browser issues.
