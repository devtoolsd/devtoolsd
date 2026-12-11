---
name: Starlight
slug: starlight
rank: 56
language: typescript
description: Documentation theme for Astro with built-in search, internationalization, and accessibility, shipping very little JavaScript.
logo: https://github.com/withastro.png?size=96
website: https://starlight.astro.build
github: withastro/starlight
year: 2023
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [docs, astro, static-site, i18n, accessibility]
related_frameworks: [astro, docusaurus, vitepress]
features:
  - "Pagefind search with no external service"
  - "Internationalization and right-to-left support"
  - "Accessible navigation and theming out of the box"
  - "Use components from any UI framework through Astro"
install:
  npm: "npm create astro@latest -- --template starlight"
---

Starlight is Astro's official docs framework. You get a sidebar, search powered by Pagefind, dark mode, and translation support without configuring any of it, and the pages ship almost no JavaScript. Because it sits on Astro, you can embed components from React, Vue, or Svelte where needed.

Its accessibility defaults and internationalization are strong points, and many popular projects have moved their docs to it.

It is newer than Docusaurus, so the plugin collection is smaller. If your site is purely documentation and performance matters, it is an excellent choice, and it is easy to extend with the rest of Astro if you later need more than docs.
