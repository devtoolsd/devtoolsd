---
name: Grafana Loki
slug: grafana-loki
rank: 60
website: https://grafana.com/oss/loki
description: Log aggregation system that indexes only labels, making log storage cheap and tightly integrated with Grafana and Prometheus.
tool_type: monitoring
pricing: freemium
open_source: true
license: AGPL-3.0
github: grafana/loki
logo: https://github.com/grafana.png?size=96
docs_url: https://grafana.com/docs/loki/latest
categories: [monitoring]

tags: [logs, grafana, labels, kubernetes, logql]
platforms: [linux]
company: Grafana Labs
languages: [go]
language: go
features:
  - Indexes labels, not full log text
  - LogQL query language similar to PromQL
  - Stores chunks in object storage
  - Collectors include Alloy and Promtail
install: |
  docker run -p 3100:3100 grafana/loki
---

Loki takes a different approach to logs than Elasticsearch. It indexes only labels such as app, namespace, and level, and stores the compressed log lines as chunks in object storage. That keeps costs low, and querying with LogQL feels like using Prometheus: select streams by label, then filter text.

It fits Kubernetes well, with the same labels you use in metrics, and Grafana lets you jump from a spike on a chart to the matching logs.

Full-text searches over huge time ranges are slower than in an engine with a full inverted index. If you need heavy log analytics, ClickHouse or Elasticsearch may be better. For cheap, label-centric logging alongside Prometheus, Loki works nicely.
