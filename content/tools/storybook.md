---
name: Storybook
slug: storybook
rank: 80
website: https://storybook.js.org
description: Workshop for building, documenting, and testing UI components in isolation, with support for React, Vue, Angular, and more.
tool_type: design
pricing: free
open_source: true
license: MIT
github: storybookjs/storybook
logo: https://github.com/storybookjs.png?size=96
docs_url: https://storybook.js.org/docs
categories: [design, testing]

tags: [components, ui, documentation, visual-testing, react]
platforms: [windows, macos, linux]
languages: [typescript]
language: typescript
features:
  - Stories show a component in each important state
  - Auto-generated docs from props and comments
  - Interaction tests and accessibility checks
  - Works with React, Vue, Angular, Svelte, and web components
install: |
  npx storybook@latest init
---

Storybook lets you develop a component without running the whole application. You write a story per state, such as empty, loading, error, and long text, and view them in a browser sidebar. That makes edge cases easy to see and keeps designers, developers, and testers looking at the same thing.

Addons add accessibility checks, interaction tests, viewport switching, and documentation pages generated from your types. Chromatic, from the same team, adds visual regression testing.

It takes setup and upkeep, and stories rot if nobody maintains them. For design systems and shared component libraries it is close to standard, and it also serves as living documentation.
