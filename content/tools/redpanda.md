---
name: Redpanda
slug: redpanda
rank: 38
website: https://www.redpanda.com
description: Kafka-API-compatible streaming platform written in C++ with no JVM or ZooKeeper, aimed at lower latency and simpler operation.
tool_type: messaging
pricing: freemium
open_source: false
license: BSL-1.1
github: redpanda-data/redpanda
logo: https://github.com/redpanda-data.png?size=96
docs_url: https://docs.redpanda.com
categories: [message-queues, data-engineering]

tags: [streaming, kafka-compatible, cpp, events, low-latency]
platforms: [linux, macos]
languages: [cpp]
language: cpp
features:
  - Works with existing Kafka clients and tools
  - Single binary with built-in schema registry and HTTP proxy
  - Thread-per-core architecture
  - Tiered storage and a managed cloud
install: |
  docker run -p 9092:9092 redpandadata/redpanda start --overprovisioned
---

Redpanda speaks the Kafka protocol but is built from scratch in C++, using a thread-per-core design and no JVM. The result is a single binary that is simpler to run and often faster at low latencies, with a schema registry and HTTP proxy bundled in.

Because existing Kafka clients, connectors, and tools work, it is a feasible drop-in for teams that find Kafka too heavy to operate.

The source is under the Business Source License, which restricts offering it as a competing service. Kafka itself has also become simpler since removing ZooKeeper, which narrows Redpanda's advantage. Benchmark your workload before switching.
