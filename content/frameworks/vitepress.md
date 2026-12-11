---
name: VitePress
slug: vitepress
rank: 62
language: typescript
description: Vite and Vue-powered static site generator built for fast documentation sites, used for Vue's own docs.
logo: https://github.com/vuejs.png?size=96
website: https://vitepress.dev
github: vuejs/vitepress
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [docs, static-site, vue, vite, markdown]
related_frameworks: [docusaurus, starlight, vue]
features:
  - "Markdown with Vue components"
  - "Instant dev server and fast production builds"
  - "Default theme with search, sidebar, and dark mode"
  - "Light client-side JavaScript"
install:
  npm: "npm add -D vitepress && npx vitepress init"
---

VitePress turns a folder of Markdown files into a documentation site with a clean default theme. It is built on Vite, so the dev server starts instantly and edits appear immediately, and the output is mostly static HTML with a small amount of JavaScript.

The Vue team uses it for their own docs, and many projects in and beyond the Vue ecosystem do the same. You can embed Vue components in Markdown when you need an interactive demo.

Customization beyond the default theme requires some Vue knowledge. It supports less out of the box than Docusaurus for versioning and localization. For fast, tidy docs with minimal configuration, it is one of the best choices.
