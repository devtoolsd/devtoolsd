---
name: pgvector
slug: pgvector
rank: 86
website: https://github.com/pgvector/pgvector
description: PostgreSQL extension that stores embeddings and runs nearest-neighbor search, so vectors live next to the rest of your data.
tool_type: database
pricing: free
open_source: true
license: PostgreSQL
github: pgvector/pgvector
docs_url: https://github.com/pgvector/pgvector#readme
categories: [vector-databases, databases]

tags: [postgresql, vector-search, embeddings, rag, hnsw]
platforms: [linux, macos, windows]
languages: [c]
language: c
features:
  - vector column type and distance operators for L2, inner product, and cosine
  - HNSW and IVFFlat approximate indexes
  - Combine similarity search with ordinary SQL filters and joins
  - Available on most managed Postgres services
install: |
  CREATE EXTENSION vector;
---

pgvector adds a `vector` type to PostgreSQL and lets you search by similarity with a normal SQL query. For many applications that is all the vector database you need. Your embeddings sit in the same table as the rows they describe, so filtering by user, date, or permission is just a WHERE clause, and you keep transactions, backups, and the tooling you already run.

It supports exact search and approximate indexes, with HNSW as the usual choice for speed. Managed providers such as Supabase, Neon, RDS, and Cloud SQL ship it.

At very large scale, tens or hundreds of millions of vectors with heavy query load, a dedicated engine like Qdrant or Milvus can pull ahead. Most teams never reach that point, and starting with pgvector avoids running a second database. It is a strong default.
