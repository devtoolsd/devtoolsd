---
name: QuestDB
slug: questdb
rank: 34
website: https://questdb.com
description: High-performance time-series database with SQL, designed for fast ingestion of market, sensor, and metrics data.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: questdb/questdb
logo: https://github.com/questdb.png?size=96
docs_url: https://questdb.io/docs
categories: [databases]
tags: [time-series, sql, finance, iot, ingestion]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Very high ingest rates over InfluxDB line protocol
  - SQL extensions for time-series queries
  - Postgres wire compatibility
  - Web console for queries and charts
install: |
  docker run -p 9000:9000 questdb/questdb
---

QuestDB focuses on workloads where timestamps dominate, such as trading ticks and sensor streams. It ingests quickly, partitions by time, and adds SQL features like `SAMPLE BY` for aggregating over intervals.

It speaks the Postgres wire protocol, so many tools connect easily. It suits finance and IoT teams who want something simpler than ClickHouse for pure time-series use.
