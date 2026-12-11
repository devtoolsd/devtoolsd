---
name: Qdrant
slug: qdrant
rank: 76
website: https://qdrant.tech
description: Rust-based vector database with fast filtered search, a payload system for metadata, and a managed cloud.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: qdrant/qdrant
logo: https://github.com/qdrant.png?size=96
docs_url: https://qdrant.tech/documentation
categories: [vector-databases, databases]

tags: [vector-search, rust, embeddings, rag, filtering]
platforms: [linux, macos, windows]
languages: [rust]
language: rust
features:
  - Filtering on payload fields during the vector search itself
  - Hybrid search with sparse and dense vectors
  - Quantization to reduce memory use
  - Clustering, replication, and a managed cloud
  - REST and gRPC APIs with many client libraries
install: |
  docker run -p 6333:6333 qdrant/qdrant
---

Qdrant is written in Rust and built for similarity search that also respects filters. You attach a JSON payload to each vector and filter on it during search, which matters for apps like multi-tenant search, product catalogs, and recommendation where "nearest neighbor" is never the whole question.

It supports sparse and dense vectors together for hybrid search, scalar and product quantization to cut memory, and distributed deployments with replication. A simple Docker command gets you running locally, and a managed cloud is available.

It is more database than library, so there is something to operate. If your data already lives in Postgres and the scale is moderate, pgvector may be simpler. When you need rich filtering and scale together, Qdrant is among the best.
