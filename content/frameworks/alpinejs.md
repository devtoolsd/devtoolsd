---
name: Alpine.js
slug: alpinejs
rank: 66
language: javascript
description: Lightweight JavaScript framework for adding interactivity directly in HTML with attributes like x-data and x-on.
logo: https://github.com/alpinejs.png?size=96
website: https://alpinejs.dev
github: alpinejs/alpine
year: 2019
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [javascript, lightweight, html, reactivity, progressive-enhancement]
related_frameworks: [htmx, vue, svelte]
features:
  - "Behavior declared in HTML attributes"
  - "Reactive data with x-data and x-model"
  - "No build step required, load from a script tag"
  - "Pairs naturally with Laravel, Rails, and Django templates"
install:
  cdn: "<script defer src=\"https://cdn.jsdelivr.net/npm/alpinejs@3.x.x/dist/cdn.min.js\"></script>"
---

Alpine.js is for the dropdown, modal, or tab strip that does not justify a build pipeline. You add `x-data` to an element, write a bit of state, and use `x-show` and `@click` in the markup. It feels like a small slice of Vue without the tooling, and loads from a script tag.

It has become a standard companion for server-rendered stacks such as Laravel, Rails, and Django, often together with htmx or Livewire. Caleb Porzio created it.

It is not meant to run a large single-page application. Once state spreads across many components, a full framework gives you better structure. For sprinkling behavior on top of server-rendered pages, it is hard to beat for simplicity.
