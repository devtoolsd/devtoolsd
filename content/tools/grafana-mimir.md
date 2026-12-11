---
name: Grafana Mimir
slug: grafana-mimir
rank: 44
website: https://grafana.com/oss/mimir
description: Horizontally scalable, long-term storage for Prometheus metrics that handles billions of active series for large organizations.
tool_type: monitoring
pricing: freemium
open_source: true
license: AGPL-3.0
github: grafana/mimir
logo: https://github.com/grafana.png?size=96
docs_url: https://grafana.com/docs/mimir/latest
categories: [monitoring]
tags: [metrics, prometheus, long-term-storage, scalability, grafana]
platforms: [linux]
company: Grafana Labs
languages: [go]
language: go
features:
  - Multi-tenant Prometheus-compatible backend
  - Object storage for cheap retention
  - Query sharding for speed
  - Part of the LGTM stack
install: |
  helm install mimir grafana/mimir-distributed
---

When one Prometheus server cannot keep up, Mimir takes over storage and queries across a cluster. It accepts remote write from many Prometheus instances and keeps blocks in object storage such as S3.

Grafana Labs developed it from Cortex, and it runs behind Grafana Cloud. Operating it yourself is a serious project, so smaller teams often choose VictoriaMetrics or Thanos for similar goals.
