---
name: Turbo
slug: turbo
rank: 54
language: javascript
description: Hotwire library that speeds up server-rendered apps by intercepting links and forms and updating the page with HTML over the wire.
logo: https://github.com/hotwired.png?size=96
website: https://turbo.hotwired.dev
github: hotwired/turbo
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [hotwire, html-over-the-wire, rails, spa-like, websockets]
related_frameworks: [stimulus, htmx, rails]
features:
  - "Turbo Drive replaces page loads with fetch and swap"
  - "Turbo Frames update parts of a page independently"
  - "Turbo Streams push changes over WebSocket or HTTP"
  - "Native bridges for iOS and Android apps"
install:
  npm: "npm install @hotwired/turbo"
---

Turbo makes a multi-page application feel like a single-page app without writing a front-end framework. Links and forms are intercepted, the response HTML is merged into the page, and frames and streams let the server update specific regions.

Rails 7 made it a default, and other backends use it too. It reduces JavaScript and keeps logic on the server, though highly interactive client states still need another tool. The native bridge helps teams wrap a web app in mobile shells.
