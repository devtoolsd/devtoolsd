---
name: Typesense
slug: typesense
rank: 52
website: https://typesense.org
description: Open-source, in-memory search engine focused on speed, typo tolerance, and easy setup, positioned as an alternative to Algolia.
tool_type: database
pricing: freemium
open_source: true
license: GPL-3.0
github: typesense/typesense
logo: https://github.com/typesense.png?size=96
docs_url: https://typesense.org/docs
categories: [search-engines]

tags: [search, c-plus-plus, typo-tolerance, in-memory, vector-search]
platforms: [linux, macos]
languages: [cpp]
language: cpp
features:
  - In-memory index for very fast queries
  - Typo tolerance, faceting, and geosearch
  - Semantic and vector search with built-in embedding models
  - High availability clustering
  - Typesense Cloud
install: |
  docker run -p 8108:8108 -v typesense-data:/data typesense/typesense:latest --data-dir /data --api-key=xyz
---

Typesense keeps its index in memory, which gives it consistently quick responses even with typos and filters. It is a single binary written in C++ with a clear REST API, and most developers can have it running with a Docker command and a few lines of client code.

It supports faceting, geo search, grouping, and vector search, including built-in embedding generation so you can add semantic queries without another service. A raft-based cluster provides high availability.

Because data must fit in RAM, very large datasets get expensive. The GPL-3.0 license also matters if you modify and distribute it. For product catalogs and documentation search, it pairs well with the InstantSearch front-end libraries.
