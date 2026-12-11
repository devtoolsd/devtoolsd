---
name: Ink
slug: ink
rank: 46
language: javascript
description: React renderer for command-line apps, so you can build terminal interfaces with components, hooks, and Flexbox layout.
logo: https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg
website: https://github.com/vadimdemedes/ink
github: vadimdemedes/ink
year: 2017
pricing: free
open_source: true
license: MIT
tool_type: other
tags: [react, cli, tui, terminal, components]
related_frameworks: [react, textual, bubble-tea]
features:
  - "Write terminal UI with JSX and hooks"
  - "Flexbox layouts through Yoga"
  - "Ecosystem of ready-made components"
  - "Used by several AI coding CLIs"
install:
  npm: "npm install ink react"
---

Ink brings React's component model to the terminal. You return `<Box>` and `<Text>` elements, and state updates re-render the output, which makes interactive CLIs easier to build for anyone who knows React.

Several well-known AI coding command-line tools use it for their interfaces. It runs on Node, so startup time and memory use are higher than a native TUI library's.
