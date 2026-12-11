---
name: Apache Flink
slug: apache-flink
rank: 62
website: https://flink.apache.org
description: Distributed engine for stateful stream processing, used for real-time analytics, event-driven apps, and continuous data pipelines.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: apache/flink
logo: https://github.com/apache.png?size=96
docs_url: https://nightlies.apache.org/flink/flink-docs-stable
categories: [data-engineering, message-queues]
tags: [streaming, real-time, stateful, sql, java]
platforms: [linux, macos]
languages: [java]
language: java
features:
  - Event-time processing with exactly-once state
  - Flink SQL for streaming queries
  - Connectors for Kafka, databases, and files
  - Runs on Kubernetes and managed services
---

Flink treats data as an endless stream and computes over it with state that survives failures. You can count events per user in a sliding window, join streams, or react to patterns, and results update continuously.

It is the main choice for serious stream processing, with managed offerings from Confluent, AWS, and others. Operating it requires understanding checkpoints and state sizes. For simple transformations, Kafka Streams or a basic consumer may be enough.
