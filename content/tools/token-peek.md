---
name: Token Peek
slug: token-peek
rank: 35
website: https://token-peek.vercel.app
description: Hover or click any element to inspect its computed CSS and resolved design tokens, then copy values or export as JSON.
long_description: |
  Token Peek is a browser extension for developers who work with design systems. Hovering or clicking any element on a page reveals its computed CSS properties, along with the resolved values of any CSS custom properties (design tokens) it uses, instead of just the variable names.

tool_type: design
pricing: free
open_source: true

github: ajitsuper4444-arch/token-peek
docs_url: https://github.com/ajitsuper4444-arch/token-peek

categories:
  - design
  - debugging

tags:
  - css
  - design-tokens
  - browser-extension
  - devtools

platforms:
  - windows
  - macos
  - linux

install: |
  Download the source from GitHub and load it as an unpacked extension in Chrome or Edge developer mode. A Microsoft Edge Add-ons Store listing is currently awaiting review.

featured: false
---

Token Peek lets a developer hover over or click any element on a page and see its computed CSS styles, along with the resolved values of any CSS custom properties it relies on. Instead of showing only a variable name, it shows what that variable actually resolves to on the current page, which helps when debugging a design system built on tokens.

The free tier covers hover and click inspection, computed CSS properties, resolved custom properties, copying individual values, and exporting the full inspection result as JSON, with no account or payment required. It also works inside same origin iframes. It is a small, early, actively maintained project, so feedback from developers who try it, especially in Microsoft Edge, is welcome through its GitHub issues.
