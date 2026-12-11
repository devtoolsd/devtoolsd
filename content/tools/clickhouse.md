---
name: ClickHouse
slug: clickhouse
rank: 82
website: https://clickhouse.com
description: Open-source columnar database for real-time analytics that scans billions of rows per second.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: ClickHouse/ClickHouse
logo: https://github.com/ClickHouse.png?size=96
docs_url: https://clickhouse.com/docs
categories: [databases, data-engineering]

tags: [olap, columnar, analytics, sql, real-time]
platforms: [linux, macos]
company: ClickHouse
languages: [cpp]
language: cpp
features:
  - Columnar storage with strong compression
  - Vectorized query execution
  - Materialized views and many table engines
  - Distributed clusters and ClickHouse Cloud
install: |
  curl https://clickhouse.com/ | sh
---

ClickHouse began at Yandex to power web analytics and was open-sourced in 2016. It stores data by column, compresses it heavily, and executes queries with vectorized code, so aggregations over huge event tables return in milliseconds to seconds. Many observability and product analytics products, including several in this directory, use it underneath.

It speaks a SQL dialect with many specialized functions, handles high-rate inserts, and offers materialized views for pre-aggregation. A managed cloud service is available.

It is not built for frequent single-row updates or transactional workloads, and schema design (sorting keys, partitions) matters a lot for performance. When your problem is fast queries on append-heavy event data, it is hard to beat.
