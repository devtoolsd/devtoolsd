---
name: Apache Pulsar
slug: apache-pulsar
rank: 42
website: https://pulsar.apache.org
description: Cloud-native distributed messaging and streaming platform with multi-tenancy and separated compute and storage.
tool_type: messaging
pricing: free
open_source: true
license: Apache-2.0
github: apache/pulsar
logo: https://github.com/apache.png?size=96
docs_url: https://pulsar.apache.org/docs
categories: [message-queues]

tags: [messaging, streaming, multi-tenant, geo-replication, java]
platforms: [linux, macos]
languages: [java]
language: java
features:
  - Topics with both queue and streaming subscription modes
  - Brokers separate from BookKeeper storage
  - Native multi-tenancy and geo-replication
  - Functions for lightweight stream processing
install: |
  docker run -p 6650:6650 -p 8080:8080 apachepulsar/pulsar:latest bin/pulsar standalone
---

Pulsar was built at Yahoo to serve many teams from one shared messaging platform. Brokers handle serving and Apache BookKeeper stores the data, so you can scale each independently. It supports both traditional queue semantics and streaming reads, and offers tenants and namespaces for isolation.

Built-in geo-replication and tiered storage appeal to organizations spanning regions.

It is conceptually larger than Kafka or NATS, with more moving parts to run, and has a smaller community and tooling ecosystem. It can be a good fit for platform teams that need strong multi-tenancy. Smaller teams often get what they need from Kafka or RabbitMQ.
