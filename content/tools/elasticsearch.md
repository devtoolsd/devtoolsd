---
name: Elasticsearch
slug: elasticsearch
rank: 80
website: https://www.elastic.co/elasticsearch
description: Distributed search and analytics engine built on Apache Lucene, now available again under an AGPL option.
tool_type: database
pricing: freemium
open_source: true
license: AGPL-3.0 / SSPL / Elastic License 2.0
github: elastic/elasticsearch
logo: https://github.com/elastic.png?size=96
docs_url: https://www.elastic.co/docs
categories: [search-engines, databases]

tags: [search, lucene, analytics, logs, elk, vector-search]
platforms: [linux, macos, windows]
company: Elastic
languages: [java]
language: java
features:
  - Full-text search with relevance scoring
  - Aggregations for analytics and log exploration
  - Vector search and hybrid retrieval
  - Part of the Elastic Stack with Kibana and Beats
install: |
  docker run -p 9200:9200 -e "discovery.type=single-node" docker.elastic.co/elasticsearch/elasticsearch:9.0.0
---

Elasticsearch turns Lucene into a distributed search server with a JSON API. It handles product search, site search, log analytics, and security data, and Kibana gives you dashboards on top. The ELK stack became a standard way to centralize logs.

In 2021 Elastic moved away from Apache-2.0 to the SSPL and Elastic License, which led Amazon to create the OpenSearch fork. In 2024 Elastic added the AGPL-3.0 as a licensing choice, so the code is open source again.

It is powerful but resource-hungry, and cluster sizing, shard counts, and mapping design require care. For smaller site search needs, Meilisearch or Typesense are far simpler. For large-scale logs and analytics, it remains a major option.
