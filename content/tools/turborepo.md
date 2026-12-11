---
name: Turborepo
slug: turborepo
rank: 72
website: https://turborepo.dev
description: Build system for JavaScript and TypeScript monorepos with task caching, parallel execution, and remote cache sharing.
tool_type: build
pricing: free
open_source: true
license: MIT
github: vercel/turborepo
logo: https://github.com/vercel.png?size=96
docs_url: https://turborepo.dev/docs
categories: [build-tools]

tags: [monorepo, caching, rust, javascript, vercel]
platforms: [windows, macos, linux]
company: Vercel
languages: [rust]
language: rust
features:
  - Caches task outputs by hashing inputs
  - Runs independent tasks in parallel
  - Remote cache shared across machines and CI
  - Pipelines configured in turbo.json
install: |
  npm install --global turbo
---

Turborepo accelerates monorepos by never doing the same work twice. It hashes the inputs of each task, such as build or test, and if it has seen that hash before, it replays the saved output instead of running again. Remote caching shares those results across your team and CI, which can cut pipelines dramatically.

You declare task dependencies in `turbo.json`, and it runs independent tasks in parallel. It sits on top of npm, pnpm, or Yarn workspaces rather than replacing them. The core was rewritten from Go to Rust.

Vercel owns it and offers hosted remote caching, though you can self-host a cache. Nx covers similar ground with more features and generators. Turborepo is the lighter choice if you want caching without much ceremony.
