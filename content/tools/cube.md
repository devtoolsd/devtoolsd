---
name: Cube
slug: cube
rank: 36
website: https://cube.dev
description: Semantic layer that defines metrics once and serves them consistently to BI tools, applications, and AI agents through APIs.
tool_type: platform
pricing: freemium
open_source: true
github: cube-js/cube
logo: https://github.com/cube-js.png?size=96
docs_url: https://cube.dev/docs
categories: [data-engineering, analytics]
tags: [semantic-layer, metrics, headless-bi, api, caching]
platforms: [web, linux]
languages: [typescript, rust]
language: typescript
features:
  - Data models describe measures and dimensions
  - SQL, REST, and GraphQL APIs
  - Pre-aggregations for fast queries
  - Access control at the semantic layer
install: |
  npx cubejs-cli create my-project
---

When every dashboard computes revenue its own way, nobody trusts the numbers. Cube defines metrics in code once, then exposes them to Tableau, notebooks, and embedded analytics through the same API, with caching for speed.

A semantic layer is also useful for AI assistants that answer data questions, since the model can ask for a governed metric instead of writing risky SQL. dbt's semantic layer and similar tools cover related ground.
