---
name: Vector
slug: vector
rank: 42
website: https://vector.dev
description: High-performance observability data pipeline from Datadog, written in Rust, that collects, transforms, and routes logs and metrics.
tool_type: monitoring
pricing: free
open_source: true
license: MPL-2.0
github: vectordotdev/vector
logo: https://github.com/vectordotdev.png?size=96
docs_url: https://vector.dev/docs
categories: [monitoring]

tags: [pipeline, logs, metrics, rust, etl]
platforms: [linux, macos, windows]
company: Datadog
languages: [rust]
language: rust
features:
  - Sources, transforms, and sinks configured in TOML or YAML
  - VRL, a small language for reshaping events
  - Delivers to dozens of destinations
  - Low memory and high throughput
install: |
  curl --proto '=https' --tlsv1.2 -sSfL https://sh.vector.dev | bash
---

Vector sits between your applications and your observability backends. It reads logs and metrics from files, Kubernetes, syslog, or Kafka, reshapes them with the Vector Remap Language, and ships them to Elasticsearch, Loki, S3, Datadog, or anywhere else. It is a fast, memory-efficient replacement for Logstash and Fluentd in many setups.

You can use it as an agent on each node or as an aggregator that receives traffic from many agents.

It is maintained by Datadog, which is open source friendly but worth keeping in mind. The OpenTelemetry Collector covers similar ground and is more standard, so choose based on features you need such as VRL and performance.
