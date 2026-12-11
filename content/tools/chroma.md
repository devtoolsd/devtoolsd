---
name: Chroma
slug: chroma
rank: 68
website: https://www.trychroma.com
description: Open-source embedding database with a very small API, popular for prototypes and local retrieval-augmented generation.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: chroma-core/chroma
logo: https://github.com/chroma-core.png?size=96
docs_url: https://docs.trychroma.com
categories: [vector-databases, databases]

tags: [vector-search, embeddings, rag, python, rust]
platforms: [linux, macos, windows]
languages: [python, rust]
language: python
features:
  - Add documents and query by text with a few lines of code
  - Runs embedded in your process, as a server, or in the managed Chroma Cloud
  - Metadata filtering and full-text search
  - Python and JavaScript clients
install: |
  pip install chromadb
---

Chroma's selling point is that you can have a working vector search in minutes. Create a collection, add some documents, and query with text. It handles embedding for you by default, which hides the details beginners usually trip over.

You can run it inside your Python process for tests and notebooks, run it as a separate server, or use the hosted Chroma Cloud. The core was rewritten in Rust for speed and scale.

It is a great choice for prototypes, small apps, and local retrieval experiments. For production workloads with heavy filtering and large datasets, compare it with Qdrant, Weaviate, and pgvector under your own load before committing.
