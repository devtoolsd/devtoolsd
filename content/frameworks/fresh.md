---
name: Fresh
slug: fresh
rank: 44
language: typescript
description: Full-stack web framework for Deno that renders on the server and sends JavaScript only for interactive islands, with no build step in development.
logo: https://github.com/freshframework.png?size=96
website: https://usefresh.dev
github: freshframework/fresh
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [deno, islands, ssr, preact, typescript]
related_frameworks: [astro, preact, hono]
features:
  - "Islands architecture ships minimal JavaScript"
  - "File-based routing and Preact components"
  - "Instant dev server on Deno"
  - "Deploys to Deno Deploy or any host"
install:
  deno: "deno run -A -r https://fresh.deno.dev"
---

Fresh renders pages on the server and hydrates only the interactive parts, called islands, which keeps pages light. It uses Preact and TypeScript, and runs on Deno without a separate build step during development.

It is a good fit for content-heavy sites on Deno. The ecosystem is smaller than Astro's or Next.js's, and recent versions moved toward Vite integration.
