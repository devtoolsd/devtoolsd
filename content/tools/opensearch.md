---
name: OpenSearch
slug: opensearch
rank: 62
website: https://opensearch.org
description: Apache-2.0 fork of Elasticsearch and Kibana started by AWS, now governed by the OpenSearch Software Foundation.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: opensearch-project/OpenSearch
logo: https://github.com/opensearch-project.png?size=96
docs_url: https://opensearch.org/docs/latest
categories: [search-engines, databases]

tags: [search, lucene, analytics, logs, aws, fork]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Elasticsearch 7.10 lineage with its own new features
  - OpenSearch Dashboards for visualization
  - Vector engine and neural search plugins
  - Managed by AWS and several other providers
install: |
  docker run -p 9200:9200 -e "discovery.type=single-node" opensearchproject/opensearch:latest
---

OpenSearch began in 2021 when AWS forked Elasticsearch 7.10 and Kibana, the last Apache-licensed versions, after Elastic changed its license. It has since diverged, adding its own features such as neural search plugins and a vector engine, and in 2024 governance moved to the Linux Foundation.

Amazon OpenSearch Service is the best-known managed offering, and many logging and observability products embed it.

If you want a permissively licensed search and analytics stack, it is the natural choice. Compatibility with newer Elasticsearch versions is not guaranteed, so client libraries and tooling should match your engine. Compare feature sets before picking, because the projects have grown apart.
