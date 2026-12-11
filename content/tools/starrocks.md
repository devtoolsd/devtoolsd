---
name: StarRocks
slug: starrocks
rank: 36
website: https://www.starrocks.io
description: High-performance analytical database for real-time queries, with a vectorized engine and a MySQL-compatible protocol.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: StarRocks/starrocks
logo: https://github.com/StarRocks.png?size=96
docs_url: https://docs.starrocks.io
categories: [databases, data-engineering]
tags: [olap, real-time, mpp, mysql-compatible, lakehouse]
platforms: [linux]
languages: [cpp, java]
language: cpp
features:
  - Sub-second analytics on large tables
  - MySQL protocol for easy connection
  - Query over Iceberg and Hudi lakes
  - Materialized views
---

StarRocks aims to serve user-facing dashboards and ad hoc analytics with low latency. It uses a columnar, vectorized engine and can query lakehouse tables directly, so teams use it as a fast serving layer on top of Iceberg data.

It competes with ClickHouse, Apache Druid, and Pinot, and is hosted by the Linux Foundation. Evaluate workloads such as joins and updates, which differ between these engines.
