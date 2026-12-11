---
name: Ghost
slug: ghost
rank: 56
website: https://ghost.org
description: Open-source publishing platform for blogs and paid newsletters, run by a nonprofit foundation, built on Node.js.
tool_type: platform
pricing: paid
open_source: true
license: MIT
github: TryGhost/Ghost
logo: https://github.com/TryGhost.png?size=96
docs_url: https://ghost.org/docs
categories: [cms]

tags: [blog, newsletter, memberships, nodejs, publishing]
platforms: [web, linux]
languages: [javascript]
language: javascript
features:
  - Clean editor with Markdown and cards
  - Built-in memberships and paid subscriptions
  - Newsletter sending and an audience dashboard
  - Content API for headless use
  - Self-host or managed Ghost(Pro)
install: |
  npm install ghost-cli -g
  ghost install
---

Ghost is for people who publish for a living. It combines a pleasant writing experience, memberships with paid tiers, and email newsletters in one product, so independent writers can run a publication without stitching together several services. The code is open source and owned by a nonprofit foundation.

You can self-host it or pay for Ghost(Pro), where revenue funds development. Themes are written with Handlebars, and a Content API supports headless front ends.

It is intentionally focused, so it lacks the plugin sprawl of WordPress. If your goal is a high-quality blog, newsletter, or membership site, it is simpler and faster. If you need a general-purpose CMS with endless extensions, WordPress is the broader choice.
