---
name: Apache Kafka
slug: apache-kafka
rank: 88
website: https://kafka.apache.org
description: Distributed event streaming platform that stores and moves very large streams of records reliably.
tool_type: messaging
pricing: free
open_source: true
license: Apache-2.0
github: apache/kafka
logo: https://github.com/apache.png?size=96
docs_url: https://kafka.apache.org/documentation
categories: [message-queues, data-engineering]

tags: [streaming, events, pubsub, log, java, scala]
platforms: [linux, macos, windows]
languages: [java, scala]
language: java
features:
  - Durable, partitioned, replicated commit log
  - Consumer groups for parallel processing
  - Kafka Connect and Kafka Streams
  - KRaft mode removes the ZooKeeper dependency
install: |
  docker run -p 9092:9092 apache/kafka:latest
---

Kafka started at LinkedIn as a way to move activity data and became the backbone of event-driven architectures. Producers append records to topics, the broker stores them durably in partitioned logs, and consumers read at their own pace and can replay history. That replay ability distinguishes it from a traditional queue.

The ecosystem includes Kafka Connect for moving data in and out of other systems and Kafka Streams for processing. Since Kafka 4.0 it runs without ZooKeeper, which simplified operations.

It is a big system, and running it well takes expertise with partition counts, retention, and rebalancing. Managed services from Confluent, AWS, and others reduce that. Use it when you need high throughput and a durable event log, not just to send a few background jobs.
