---
name: Elysia
slug: elysia
rank: 54
language: typescript
description: Ergonomic TypeScript web framework optimized for Bun, with end-to-end type safety and fast performance.
logo: https://github.com/elysiajs.png?size=96
website: https://elysiajs.com
github: elysiajs/elysia
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [backend, bun, typescript, api, type-safe]
related_frameworks: [hono, fastify, express]
features:
  - "Type inference from route definitions to client"
  - "Eden client gives typed API calls, similar to tRPC"
  - "Schema validation with TypeBox"
  - "Designed for Bun, with Node support"
install:
  bun: "bun create elysia my-app"
---

Elysia is a backend framework for Bun that leans heavily on TypeScript inference. You declare a route with a validation schema, and the types of the request, response, and context follow automatically, with an Eden client that gives the front end typed calls without code generation.

Benchmarks show it among the fastest frameworks on Bun, and its plugin system and lifecycle hooks are well designed.

It is tied closely to Bun, whose future now sits inside Anthropic, and the TypeScript type gymnastics can slow editors on large codebases. If you are committed to Bun and want an API framework with great types, it is a pleasure. Hono is the more portable choice across runtimes.
