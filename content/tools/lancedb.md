---
name: LanceDB
slug: lancedb
rank: 52
website: https://lancedb.com
description: Embedded vector database built on the Lance columnar format, designed for multimodal data and local-first use.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: lancedb/lancedb
logo: https://github.com/lancedb.png?size=96
docs_url: https://lancedb.github.io/lancedb
categories: [vector-databases, databases]

tags: [vector-search, rust, embedded, columnar, multimodal]
platforms: [linux, macos, windows]
languages: [rust]
language: rust
features:
  - Serverless, embedded library with no separate process
  - Stores vectors with images, text, and other data in the Lance format
  - Full-text and vector search with SQL-style filters
  - Can read data directly from object storage such as S3
install: |
  pip install lancedb
---

LanceDB works like SQLite for vectors. It runs inside your application, stores data in the Lance columnar format on local disk or object storage, and needs no server. That makes it attractive for desktop apps, notebooks, and serverless functions.

Because the Lance format stores images, video frames, and text next to embeddings, it suits multimodal datasets and machine learning pipelines where you also want fast scans over large files.

It is younger than the established options, and the ecosystem is smaller. For local-first apps or analytics-heavy workloads over vectors, it is an elegant choice. For a multi-user service with heavy concurrent writes, a client-server database may be a better match.
