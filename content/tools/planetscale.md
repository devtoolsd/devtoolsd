---
name: PlanetScale
slug: planetscale
rank: 58
website: https://planetscale.com
description: Managed database platform built on Vitess for MySQL, with branching workflows and, more recently, Postgres support.
tool_type: database
pricing: paid
open_source: false
docs_url: https://planetscale.com/docs
categories: [databases]

tags: [mysql, vitess, postgres, branching, managed]
platforms: [web]
company: PlanetScale
features:
  - Vitess sharding behind a managed MySQL service
  - Database branches and deploy requests for schema changes
  - Insights for slow-query analysis
  - Postgres offering added in 2025
---

PlanetScale made its name by bringing Git-style branching to schema changes. You create a branch, alter tables, test, then deploy through a request that applies the change without locking the production table. It runs on Vitess, the sharding system that scaled YouTube's MySQL, so it is designed for large workloads.

Its query insights help find slow statements, and in 2025 the company added managed Postgres alongside MySQL.

The free Hobby plan was removed in 2024, so it is now a paid service from the start, which pushed many hobby projects elsewhere. If you value a polished developer experience on a database that needs to scale, it is a strong candidate. For small projects, a cheaper managed Postgres or SQLite may be enough.
