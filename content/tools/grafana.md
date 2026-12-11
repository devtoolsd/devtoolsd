---
name: Grafana
slug: grafana
rank: 90
website: https://grafana.com
description: Open-source platform for dashboards and observability that visualizes data from Prometheus, Loki, SQL databases, and dozens of other sources.
tool_type: monitoring
pricing: freemium
open_source: true
license: AGPL-3.0
github: grafana/grafana
logo: https://github.com/grafana.png?size=96
docs_url: https://grafana.com/docs/grafana/latest
categories: [monitoring]

tags: [dashboards, visualization, alerting, metrics, logs]
platforms: [linux, macos, windows, web]
company: Grafana Labs
languages: [go, typescript]
language: go
features:
  - Dashboards with many panel types
  - Data sources for Prometheus, Loki, Tempo, Elasticsearch, and SQL
  - Unified alerting
  - Plugins and Grafana Cloud
install: |
  docker run -d -p 3000:3000 grafana/grafana
---

Grafana is where most teams look at their metrics. It does not store data itself. It connects to Prometheus, Loki for logs, Tempo for traces, Elasticsearch, Postgres, and dozens of other sources, and lets you build dashboards with graphs, tables, heatmaps, and maps. Alerts can fire from any panel query.

Grafana Labs also sells a hosted stack, Grafana Cloud, and publishes the Loki, Tempo, and Mimir projects that make up the LGTM set. The license has been AGPL-3.0 since 2021.

Dashboards multiply and rot, so treat them like code, store them in Git, and delete the ones nobody checks. It is a flexible, free way to visualize nearly anything.
