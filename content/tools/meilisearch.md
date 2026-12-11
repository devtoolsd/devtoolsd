---
name: Meilisearch
slug: meilisearch
rank: 66
website: https://www.meilisearch.com
description: Fast, typo-tolerant search engine written in Rust, designed to give instant search-as-you-type with little setup.
tool_type: database
pricing: freemium
open_source: true
license: MIT
github: meilisearch/meilisearch
logo: https://github.com/meilisearch.png?size=96
docs_url: https://www.meilisearch.com/docs
categories: [search-engines]

tags: [search, rust, typo-tolerance, instant-search, hybrid]
platforms: [linux, macos, windows]
languages: [rust]
language: rust
features:
  - Typo tolerance and relevance tuned out of the box
  - Filters, facets, and sorting
  - Hybrid keyword and vector search
  - Simple REST API and SDKs for many languages
install: |
  curl -L https://install.meilisearch.com | sh
---

Meilisearch aims for the search box experience users expect from Algolia, but you host it yourself. Index some JSON documents, and queries return ranked results in milliseconds, tolerating typos and matching as the user types. Defaults are good, so you get decent relevance without reading about analyzers.

It supports filtering, faceting, and hybrid search that combines keywords with embeddings. A cloud service is available for those who prefer not to run it.

It is aimed at site, app, and catalog search and not at log analytics or very large clusters, where Elasticsearch and OpenSearch dominate. The community edition is MIT licensed, with some enterprise features such as sharding under a commercial license.
