---
name: Neon
slug: neon
rank: 72
website: https://neon.com
description: Serverless Postgres with separated storage and compute, instant database branching, and scale-to-zero pricing.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: neondatabase/neon
logo: https://github.com/neondatabase.png?size=96
docs_url: https://neon.com/docs
categories: [databases]

tags: [postgres, serverless, branching, managed, databricks]
platforms: [web]
company: Databricks
languages: [rust]
language: rust
features:
  - Compute scales to zero when idle
  - Branches copy a database instantly using copy-on-write storage
  - Autoscaling and point-in-time restore
  - Connection pooling and a serverless driver
install: |
  npm install @neondatabase/serverless
---

Neon is Postgres with the storage layer rebuilt for the cloud. Because storage and compute are separate, an idle database costs almost nothing and wakes in a moment when a query arrives. Branching copies an entire database with copy-on-write, so you can give each pull request or test run its own realistic data.

That combination is useful for preview environments, per-tenant databases, and AI agents that need disposable databases. It integrates with Vercel and many ORMs, and the core storage engine is open source in Rust.

Databricks acquired the company in 2025. Cold starts add a small delay after idle periods, which matters for latency-sensitive paths. If you want Postgres without managing servers and like branching workflows, it is a leading option.
