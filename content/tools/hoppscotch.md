---
name: Hoppscotch
slug: hoppscotch
rank: 48
website: https://hoppscotch.io
description: Lightweight, open-source API development tool that runs in the browser and can be self-hosted for teams.
tool_type: api
pricing: freemium
open_source: true
license: MIT
github: hoppscotch/hoppscotch
logo: https://github.com/hoppscotch.png?size=96
docs_url: https://docs.hoppscotch.io
categories: [api-tools]

tags: [api, rest, graphql, websocket, self-hosted]
platforms: [web, windows, macos, linux]
languages: [typescript]
language: typescript
features:
  - Fast web interface with no install
  - REST, GraphQL, WebSocket, SSE, and MQTT
  - Collections and environments
  - Self-hostable community edition
install: |
  docker run -p 3000:3000 hoppscotch/hoppscotch
---

Hoppscotch opens in a browser tab and is ready in a second. You can send REST and GraphQL requests, test WebSockets and server-sent events, and organize requests into collections, all without installing anything.

Teams can self-host the open-source edition to keep data inside their network, with an enterprise edition adding access controls.

Browser-based tools face CORS limits for some requests, so an agent or desktop app is sometimes needed. For quick tests and lightweight team sharing, it is a handy option, and it works well as an everyday scratchpad.
