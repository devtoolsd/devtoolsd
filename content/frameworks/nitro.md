---
name: Nitro
slug: nitro
rank: 52
language: typescript
description: Server engine that powers Nuxt, SolidStart, and TanStack Start, with file-based routes, auto-imports, and deployment presets for many platforms.
logo: https://github.com/nitrojs.png?size=96
website: https://nitro.build
github: nitrojs/nitro
year: 2021
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [server, universal, deployment, edge, h3]
related_frameworks: [nuxt, hono, solid-start, tanstack-start]
features:
  - "Deploy presets for Node, Cloudflare, Vercel, Netlify, and more"
  - "File-based API routes"
  - "Built-in storage and caching layers"
  - "Small output bundles and fast cold starts"
install:
  npm: "npx giget@latest nitro my-server"
---

Nitro is the server layer many meta-frameworks share. It bundles your routes and handlers into an output tailored for the target platform, so the same code can run on Node, in a Cloudflare Worker, or as a static site with API functions.

You can also use it on its own for a small server with file-based routing and built-in caching. Its H3 core is lightweight and portable. Hono is a similar choice if you want an explicit router instead of file conventions.
