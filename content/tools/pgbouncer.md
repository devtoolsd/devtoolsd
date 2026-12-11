---
name: PgBouncer
slug: pgbouncer
rank: 50
website: https://www.pgbouncer.org
description: Lightweight connection pooler for PostgreSQL that lets thousands of clients share a small number of database connections.
tool_type: devops
pricing: free
open_source: true
license: ISC
github: pgbouncer/pgbouncer
logo: https://github.com/pgbouncer.png?size=96
docs_url: https://www.pgbouncer.org/usage.html
categories: [databases]

tags: [postgresql, pooling, connections, proxy, c]
platforms: [linux, macos]
languages: [c]
language: c
features:
  - Session, transaction, and statement pooling modes
  - Very low memory footprint
  - Online reconfiguration and pause or resume
  - Works with any Postgres client
install: |
  brew install pgbouncer
---

Every PostgreSQL connection is a separate process with real memory cost, so a few hundred connections can strain a server. PgBouncer sits in front, accepts thousands of client connections, and multiplexes them over a small pool. Serverless functions and busy web apps rely on it to avoid exhausting the database.

Transaction pooling mode gives the best density but breaks features that depend on session state, such as prepared statements in some drivers and advisory locks. Know which mode your application can tolerate.

Many managed providers now bundle a pooler, sometimes PgBouncer itself and sometimes alternatives like PgCat or Supavisor. If you self-host Postgres and see connection errors under load, this is usually the first fix.
