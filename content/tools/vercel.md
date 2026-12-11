---
name: Vercel
slug: vercel
rank: 90
website: https://vercel.com
description: Frontend cloud from the creators of Next.js, offering Git-based deploys, preview URLs, edge functions, and an AI toolkit.
tool_type: cloud
pricing: freemium
open_source: false
github: vercel/vercel
logo: https://github.com/vercel.png?size=96
docs_url: https://vercel.com/docs
categories: [paas-hosting, cloud-platforms]

tags: [hosting, nextjs, edge, serverless, previews, frontend]
platforms: [web]
company: Vercel
features:
  - Push to Git and get a production or preview deployment
  - Native support for Next.js and many other frameworks
  - Serverless and edge functions, plus image optimization
  - Analytics, firewall, and an AI Gateway
install: |
  npm install -g vercel
---

Vercel made deploying a frontend feel like pushing a commit. Each pull request gets a unique preview URL, merging to main promotes to production, and the platform handles builds, CDN caching, TLS, and serverless functions without a config file. Being the company behind Next.js, it supports new framework features first.

It also offers an AI SDK, an AI Gateway for routing model requests, and the v0 app builder, extending the platform toward AI products.

Costs can climb quickly with traffic and function usage, and some features work best inside its own ecosystem, so lock-in is a fair worry. For frontend-heavy projects, especially with Next.js, the developer experience is hard to beat. Alternatives include Netlify, Cloudflare Pages, and self-hosting.
