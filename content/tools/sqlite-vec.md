---
name: sqlite-vec
slug: sqlite-vec
rank: 40
website: https://github.com/asg017/sqlite-vec
description: Small SQLite extension for storing and searching vector embeddings, written in C with no dependencies.
tool_type: database
pricing: free
open_source: true
license: MIT OR Apache-2.0
github: asg017/sqlite-vec
docs_url: https://alexgarcia.xyz/sqlite-vec
categories: [vector-databases, databases]

tags: [sqlite, vector-search, embeddings, extension, c]
platforms: [linux, macos, windows, web]
languages: [c]
language: c
features:
  - Virtual tables for vector storage and KNN search
  - Runs anywhere SQLite runs, including WebAssembly
  - No dependencies and a tiny footprint
  - Bindings for Python, Node.js, Go, Rust, and others
install: |
  pip install sqlite-vec
---

sqlite-vec brings vector search to the world's most deployed database. It is a loadable SQLite extension written in plain C, so it works wherever SQLite does: servers, phones, browsers through WebAssembly, and embedded devices.

You create a virtual table, insert vectors, and run nearest-neighbor queries with ordinary SQL. For small to medium datasets, the brute-force search is fast enough, and the simplicity is the point.

It suits local-first apps, personal knowledge tools, and agents that keep memory in a single file. It does not offer the approximate indexes of larger systems, so very large collections need a different tool.
