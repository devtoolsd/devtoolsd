---
name: Verdaccio
slug: verdaccio
rank: 40
website: https://verdaccio.org
description: Lightweight private npm registry and proxy that caches public packages and hosts your own, set up with a single command.
tool_type: devops
pricing: free
open_source: true
license: MIT
github: verdaccio/verdaccio
logo: https://github.com/verdaccio.png?size=96
docs_url: https://verdaccio.org/docs/what-is-verdaccio
categories: [package-managers]
tags: [npm, registry, proxy, private-packages, nodejs]
platforms: [linux, macos, windows]
languages: [typescript]
language: typescript
features:
  - Private npm registry with authentication
  - Proxy and cache for npmjs.org
  - Plugins for storage and auth
  - Handy for testing publishing locally
install: |
  npm install -g verdaccio
---

Verdaccio is the easy way to run your own npm registry. It stores packages you publish privately and caches public ones, which speeds up CI and protects against upstream outages.

Library authors use it to test releases locally, and monorepo tools use it in end-to-end tests. For serious enterprise needs, a hosted registry or Artifactory may offer more features.
