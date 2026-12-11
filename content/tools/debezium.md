---
name: Debezium
slug: debezium
rank: 54
website: https://debezium.io
description: Open-source change data capture platform that streams database changes into Kafka, turning row-level inserts, updates, and deletes into events.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: debezium/debezium
logo: https://github.com/debezium.png?size=96
docs_url: https://debezium.io/documentation
categories: [data-engineering, message-queues]
tags: [cdc, kafka, streaming, replication, red-hat]
platforms: [linux]
company: Red Hat
languages: [java]
language: java
features:
  - Reads database logs, not tables, so it adds little load
  - Connectors for PostgreSQL, MySQL, MongoDB, SQL Server, and more
  - Runs on Kafka Connect or as an embedded engine
  - Standalone server option
install: |
  docker run -it --rm quay.io/debezium/server
---

Change data capture lets other systems react to what happens in a database without polling or dual writes. Debezium reads the transaction log and emits a stream of change events, which you can use to update search indexes, caches, and data warehouses.

It is the backbone of many event-driven architectures and the outbox pattern. Operating it means handling schema changes and log retention carefully. Managed CDC services exist if you prefer not to run Kafka Connect yourself.
