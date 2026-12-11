---
name: Jaeger
slug: jaeger
rank: 52
website: https://www.jaegertracing.io
description: Open-source distributed tracing platform from Uber for monitoring and troubleshooting request flows across microservices.
tool_type: monitoring
pricing: free
open_source: true
license: Apache-2.0
github: jaegertracing/jaeger
logo: https://github.com/jaegertracing.png?size=96
docs_url: https://www.jaegertracing.io/docs
categories: [monitoring]

tags: [tracing, microservices, cncf, opentelemetry, latency]
platforms: [linux, macos]
languages: [go]
language: go
features:
  - Trace search and timeline views
  - Service dependency graph
  - Native OpenTelemetry support in version 2
  - Storage in Elasticsearch, Cassandra, or ClickHouse
install: |
  docker run -p 16686:16686 -p 4317:4317 jaegertracing/jaeger
---

Jaeger shows how a single request travels through your services and where it spent its time. You open a trace, see a timeline of spans, and quickly spot the slow database call or the service that retried five times. It came from Uber and graduated in the CNCF.

Version 2 rebuilt it on top of the OpenTelemetry Collector, so it accepts OTLP data natively. It stores traces in Elasticsearch, Cassandra, or other backends.

It handles tracing only, so you pair it with Prometheus and a logging system. Grafana Tempo is a lighter-weight alternative that uses object storage. For learning tracing locally, Jaeger's all-in-one container is one of the easiest ways to see results.
