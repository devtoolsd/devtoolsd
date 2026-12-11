---
name: PostgreSQL
slug: postgresql
rank: 96
website: https://postgresql.org
description: Advanced open-source relational database known for correctness, extensibility, and a long record of reliability.
tool_type: database
pricing: free
open_source: true
license: PostgreSQL
github: postgres/postgres
docs_url: https://postgresql.org/docs
categories: [databases]
tags: [sql, relational, acid, extensions, jsonb, mvcc]
platforms: [windows, macos, linux]
languages: [c]
language: c
frameworks: [django, laravel, express, nextjs, rails]
featured: true
features:
  - ACID transactions with MVCC and strong standards compliance
  - JSONB, arrays, full-text search, and rich data types
  - Extensions such as PostGIS, pgvector, and TimescaleDB
  - Logical and streaming replication
  - Available as a managed service on every major cloud
install: |
  brew install postgresql@17
  # or use Docker
  docker run -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres
---

PostgreSQL has been developed in the open for more than 30 years, and it has become the default relational database for new projects. It is strict about data integrity, supports a very complete dialect of SQL, and handles workloads from small apps to multi-terabyte systems. For several years it has topped Stack Overflow's rankings of the databases developers use.

Its real advantage is extensibility. Extensions add geographic data with PostGIS, time-series storage with TimescaleDB, and vector similarity search with pgvector, which makes it a practical single database for many AI applications. JSONB columns let you mix document-style data with relational tables, so you rarely need a separate NoSQL store for early products.

Managed offerings from AWS, Google, Azure, Supabase, and Neon take away most of the operations work. If you are choosing a first database for a web application, start here. Learn indexes, `EXPLAIN`, and connection pooling with PgBouncer, because those cover most performance problems.
