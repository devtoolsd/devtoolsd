---
name: Next.js
slug: nextjs
rank: 94
website: https://nextjs.org
description: Full-stack React framework from Vercel with file-based routing, server rendering, Server Components, and API routes.
tool_type: framework
pricing: free
open_source: true
license: MIT
github: vercel/next.js
docs_url: https://nextjs.org/docs
categories: [web-frameworks]
tags: [react, ssr, ssg, typescript, app-router, vercel]
platforms: [web]
languages: [javascript, typescript]
language: javascript
company: Vercel
featured: true
features:
  - App Router with layouts, Server Components, and streaming
  - Server Actions for mutations without writing an API layer
  - Static and server rendering, with incremental regeneration
  - Image, font, and script optimization
  - Turbopack bundler and first-class Vercel deployment
install: |
  npx create-next-app@latest
---

Next.js is the most widely used way to build a production React application. It adds file-based routing, data loading on the server, caching, image optimization, and a build pipeline, so you can focus on pages and features. The App Router and React Server Components moved much of the rendering work to the server, which can cut the JavaScript sent to the browser.

It is flexible about deployment. Vercel offers the smoothest hosting, but Next.js also runs in Docker on any server and on other platforms through adapters. Its caching rules have changed across major versions and are the most common source of confusion, so read the current documentation instead of older tutorials.

Teams that want less magic often compare it with React Router and TanStack Start, and content sites may prefer Astro. For a typical SaaS or marketing site with dynamic pages, it remains a safe default with a large hiring pool.
