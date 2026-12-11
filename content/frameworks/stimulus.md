---
name: Stimulus
slug: stimulus
rank: 48
language: javascript
description: Modest JavaScript framework from Basecamp that adds behavior to server-rendered HTML through controllers connected with data attributes.
logo: https://github.com/hotwired.png?size=96
website: https://stimulus.hotwired.dev
github: hotwired/stimulus
year: 2017
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [hotwire, rails, html-over-the-wire, progressive-enhancement]
related_frameworks: [htmx, alpinejs, rails]
features:
  - "Controllers attach to elements with data-controller"
  - "Targets and actions declared in HTML"
  - "Works with Turbo for fast navigation"
  - "Tiny with no build step required"
install:
  npm: "npm install @hotwired/stimulus"
---

Stimulus assumes the server renders your HTML and only asks JavaScript to sprinkle behavior. You write a small controller class, mark up elements with `data-controller` and `data-action`, and Stimulus wires them together as the page changes.

It pairs with Turbo as part of the Hotwire approach used by Rails, and works anywhere HTML is generated on the server. If your front end is mostly interactive widgets, a framework like React is more suitable.
