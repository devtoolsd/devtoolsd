---
name: TanStack Start
slug: tanstack-start
rank: 60
language: typescript
description: Full-stack React and Solid framework built on TanStack Router and Vite, with type-safe routing and server functions.
logo: https://github.com/TanStack.png?size=96
website: https://tanstack.com/start
github: TanStack/router
year: 2024
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [fullstack, react, ssr, type-safe, routing, vite]
related_frameworks: [nextjs, react-router, solid]
features:
  - "Fully type-safe routes, search params, and loaders"
  - "Server functions that run on the server and are called like functions"
  - "SSR and streaming with Vite"
  - "Deploys to many hosts through Nitro"
install:
  npm: "npm create @tanstack/start@latest"
---

TanStack Start builds a full-stack framework on top of TanStack Router, known for type-safe routing that checks links and search parameters at compile time. Server functions let you write code that runs on the server and call it from components as if it were local, with types flowing through.

It uses Vite for development and builds, and Nitro for deployment, so it runs on Node, Cloudflare, Vercel, and others without lock-in. It comes from Tanner Linsley, the author of TanStack Query and Table.

It reached release candidate stage in 2025, and the ecosystem and docs are younger than Next.js. For teams that value explicit data loading and strong typing over framework magic, it is among the most promising options.
