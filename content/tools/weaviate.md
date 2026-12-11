---
name: Weaviate
slug: weaviate
rank: 66
website: https://weaviate.io
description: Open-source vector database written in Go, with hybrid search, built-in vectorizer modules, and multi-tenancy.
tool_type: database
pricing: freemium
open_source: true
license: BSD-3-Clause
github: weaviate/weaviate
logo: https://github.com/weaviate.png?size=96
docs_url: https://docs.weaviate.io
categories: [vector-databases, databases]

tags: [vector-search, go, hybrid-search, rag, graphql]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Hybrid keyword and vector search
  - Optional modules that generate embeddings for you
  - Multi-tenancy for SaaS applications
  - Compression options for large collections
  - Self-hosted or managed cloud
install: |
  docker run -p 8080:8080 -p 50051:50051 cr.weaviate.io/semitechnologies/weaviate
---

Weaviate stores objects and their vectors together and offers hybrid search that blends keyword scoring with semantic similarity. Optional modules can call an embedding service for you at import and query time, so you can store plain text and let the database handle the rest.

Multi-tenancy is built in, which suits SaaS products that need an isolated index per customer. It also supports compression techniques to keep memory use under control as collections grow.

The feature set is broad, and that makes it a bit heavier to learn than Chroma or Qdrant. It is a good fit for teams that want one system covering keyword and vector search with a managed option available.
