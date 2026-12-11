---
name: Turso
slug: turso
rank: 48
website: https://turso.tech
description: SQLite-compatible database platform built on libSQL, designed for many small databases and edge replication.
tool_type: database
pricing: freemium
open_source: true
license: MIT
github: tursodatabase/libsql
logo: https://github.com/tursodatabase.png?size=96
docs_url: https://docs.turso.tech
categories: [databases]

tags: [sqlite, libsql, edge, embedded-replicas, serverless]
platforms: [web, linux, macos, windows]
company: Turso
languages: [c, rust]
language: rust
features:
  - libSQL, an open fork of SQLite that adds networking and extensions
  - Embedded replicas that sync to a local file
  - Database per tenant at low cost
  - Native vector search
install: |
  brew install tursodatabase/tap/turso
---

Turso takes SQLite's strengths and adds the missing network layer. libSQL, its open-contribution fork, allows remote access, replication, and extensions, and the hosted platform makes it cheap to create thousands of small databases, one per user or tenant. Embedded replicas keep a local copy on your server for microsecond reads.

It fits edge and serverless applications where a traditional database connection pool is awkward. The team is also building a ground-up Rust rewrite of SQLite as part of the project's next stage.

It remains a newer ecosystem than Postgres, and write throughput is bounded by SQLite's single-writer model. If your data model is naturally partitioned by customer, it is a neat way to avoid giant shared tables.
