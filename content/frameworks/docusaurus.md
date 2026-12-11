---
name: Docusaurus
slug: docusaurus
rank: 66
language: javascript
description: Meta's React-based static site generator for documentation sites, with versioning, search, i18n, and MDX out of the box.
logo: https://github.com/meta.png?size=96
website: https://docusaurus.io
github: meta/docusaurus
year: 2017
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [docs, static-site, react, mdx, versioning]
related_frameworks: [vitepress, starlight, react]
features:
  - "Markdown and MDX pages with React components inside"
  - "Versioned documentation"
  - "Built-in internationalization and search integration"
  - "Blog and landing pages in the same site"
install:
  npm: "npx create-docusaurus@latest my-site classic"
---

Docusaurus makes documentation sites easy to launch. You write Markdown or MDX, drop in React components when you need interactivity, and get a site with sidebars, search, a blog, and dark mode. Version snapshots let you keep docs for older releases next to the latest.

It powers documentation for many open-source projects and companies, and plugins cover analytics, redirects, and more.

Builds can get slow on large sites, and it carries the weight of a React app even when your docs are static. Starlight and VitePress are lighter alternatives. If you like React and want versioning and i18n without assembling them yourself, it is a solid default.
