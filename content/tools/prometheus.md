---
name: Prometheus
slug: prometheus
rank: 90
website: https://prometheus.io
description: Open-source monitoring system and time-series database that scrapes metrics and powers alerting, a CNCF graduated project.
tool_type: monitoring
pricing: free
open_source: true
license: Apache-2.0
github: prometheus/prometheus
logo: https://github.com/prometheus.png?size=96
docs_url: https://prometheus.io/docs
categories: [monitoring]

tags: [metrics, time-series, alerting, cncf, promql]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Pull-based collection from instrumented targets
  - PromQL for querying and alerting rules
  - Service discovery for Kubernetes and clouds
  - Alertmanager handles routing and silencing
  - Exporters for databases, hardware, and more
install: |
  docker run -p 9090:9090 prom/prometheus
---

Prometheus came out of SoundCloud and became the standard for metrics in cloud-native systems. It periodically scrapes HTTP endpoints exposed by your services, stores the samples as time series, and lets you query them with PromQL. Rules turn queries into alerts, delivered through Alertmanager.

The ecosystem includes exporters for nearly everything, from Linux hosts to Postgres, and client libraries for most languages. Kubernetes exposes metrics in its format, which is why the two grew up together. Grafana usually draws the dashboards.

A single Prometheus server is not built for long-term, massively scaled storage, so people add Thanos, Mimir, or VictoriaMetrics. High-cardinality labels can blow up memory, so be careful what you label. The project stays the baseline for open metrics.
