---
name: Thanos
slug: thanos
rank: 44
website: https://thanos.io
description: CNCF project that adds long-term storage, global querying, and high availability to Prometheus using object storage.
tool_type: monitoring
pricing: free
open_source: true
license: Apache-2.0
github: thanos-io/thanos
logo: https://github.com/thanos-io.png?size=96
docs_url: https://thanos.io/tip/thanos/getting-started.md
categories: [monitoring]
tags: [prometheus, metrics, long-term-storage, cncf, high-availability]
platforms: [linux]
languages: [go]
language: go
features:
  - Sidecar uploads Prometheus blocks to object storage
  - Query layer merges data across clusters
  - Downsampling for long retention
  - Compatible with the Prometheus API
---

Thanos grew from the need to keep Prometheus data for months or years and to query many Prometheus servers at once. A sidecar ships blocks to object storage, and a querier fans out across everything, deduplicating overlapping data.

It is modular, so you deploy only the components you need. Many teams find it simpler than running Cortex or Mimir, while newer options like VictoriaMetrics reduce the moving parts further.
