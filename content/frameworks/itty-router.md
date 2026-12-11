---
name: itty-router
slug: itty-router
rank: 28
language: typescript
description: Tiny router for edge and serverless environments such as Cloudflare Workers, weighing under a kilobyte.
website: https://itty.dev
github: kwhitley/itty-router
year: 2020
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [router, edge, cloudflare-workers, minimal, typescript]
related_frameworks: [hono, elysia]
features:
  - "Around 500 bytes of code"
  - "Works on Workers, Bun, Deno, and Node"
  - "Middleware and typed routes"
  - "Standard Request and Response objects"
install:
  npm: "npm install itty-router"
---

itty-router is a router that does very little, and does it in a few hundred bytes. It matches paths and methods to handlers that take a standard `Request` and return a `Response`, which is all most Workers need.

That makes it useful when cold-start size matters or when a larger framework feels like overkill. Add middleware for CORS, JSON parsing, and errors as needed.

Hono has captured most of the attention in this space with a richer feature set and larger community. Use itty-router for very small scripts and for learning how routing works from scratch.
