---
name: Preact
slug: preact
rank: 64
language: javascript
description: Fast 3 KB alternative to React with the same API, available through a compatibility layer for most React libraries.
logo: https://github.com/preactjs.png?size=96
website: https://preactjs.com
github: preactjs/preact
year: 2015
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [ui, frontend, components, lightweight, signals]
related_frameworks: [react, solid, svelte]
features:
  - "React-like API in about 3 KB gzipped"
  - "preact/compat runs many React libraries unchanged"
  - "Signals for fine-grained reactivity"
  - "Works with Vite and common build tools"
install:
  npm: "npm create preact"
---

Preact keeps React's component model and hooks while shrinking the runtime to a few kilobytes. Jason Miller started it in 2015, and it is popular for widgets, embedded apps, and sites where every kilobyte of JavaScript matters. Through the `preact/compat` alias, many React packages work without changes.

It also pioneered adding Signals, a fine-grained reactivity model that updates only the parts of the page that depend on a changed value. Some React ecosystem features, such as server components, are not part of it.

Choose Preact when bundle size is a priority or you are building something that must embed in someone else's page. For a large application that relies on the latest React features and tooling, React itself is the safer choice.
