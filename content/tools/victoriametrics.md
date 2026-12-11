---
name: VictoriaMetrics
slug: victoriametrics
rank: 44
website: https://victoriametrics.com
description: Fast, cost-efficient time-series database and monitoring solution that is compatible with Prometheus and scales to large clusters.
tool_type: monitoring
pricing: freemium
open_source: true
license: Apache-2.0
github: VictoriaMetrics/VictoriaMetrics
logo: https://github.com/VictoriaMetrics.png?size=96
docs_url: https://docs.victoriametrics.com
categories: [monitoring, databases]
tags: [metrics, prometheus, time-series, long-term-storage, go]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Accepts Prometheus remote write and scrape configs
  - High compression and low memory use
  - MetricsQL extends PromQL
  - Single-node and cluster versions
install: |
  docker run -p 8428:8428 victoriametrics/victoria-metrics
---

VictoriaMetrics stores Prometheus metrics for long periods using much less disk and memory than Prometheus itself. You point your Prometheus servers at it with remote write, and Grafana queries it as if it were Prometheus.

Teams adopt it when retention and cost become problems. Its sibling products handle logs and traces, and a single binary makes trying it out easy.
