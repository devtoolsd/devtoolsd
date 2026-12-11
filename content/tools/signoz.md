---
name: SigNoz
slug: signoz
rank: 44
website: https://signoz.io
description: Open-source observability platform built on OpenTelemetry and ClickHouse, offering metrics, traces, and logs in one interface.
tool_type: monitoring
pricing: freemium
open_source: true
license: MIT
github: SigNoz/signoz
logo: https://github.com/SigNoz.png?size=96
docs_url: https://signoz.io/docs
categories: [monitoring]

tags: [apm, opentelemetry, clickhouse, datadog-alternative]
platforms: [linux]
languages: [go, typescript]
language: go
features:
  - Unified view of metrics, traces, and logs
  - Native OpenTelemetry ingestion
  - Dashboards and alerts
  - Self-hosted or SigNoz Cloud
install: |
  git clone https://github.com/SigNoz/signoz.git && cd signoz/deploy && ./install.sh
---

SigNoz aims to be an open-source Datadog. It ingests OpenTelemetry data, stores it in ClickHouse, and gives you one application for traces, metrics, and logs, with service maps, dashboards, and alerts. Because of the OTel foundation you can start without a vendor agent.

Self-hosting works with Docker or Kubernetes, and a cloud version exists. ClickHouse makes queries fast even with large volumes.

You take on operating a ClickHouse cluster when self-hosting, and the feature depth still trails the big commercial vendors. For teams who want one tool in place of a Grafana, Prometheus, Loki, and Tempo assembly, it is worth evaluating.
