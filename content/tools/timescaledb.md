---
name: TimescaleDB
slug: timescaledb
rank: 54
website: https://www.tigerdata.com
description: PostgreSQL extension for time-series and event data, adding automatic partitioning, compression, and continuous aggregates.
tool_type: database
pricing: freemium
open_source: false
license: Apache-2.0 and Timescale License
github: timescale/timescaledb
logo: https://github.com/timescale.png?size=96
docs_url: https://docs.timescale.com
categories: [databases]

tags: [postgres, time-series, extension, iot, metrics]
platforms: [linux, macos, windows]
company: TigerData
languages: [c]
language: c
features:
  - Hypertables partition data by time automatically
  - Native columnar compression
  - Continuous aggregates for rollups
  - Full PostgreSQL compatibility
install: |
  CREATE EXTENSION IF NOT EXISTS timescaledb;
---

TimescaleDB keeps you inside PostgreSQL while adding what time-series data needs. A hypertable looks like a normal table but splits itself into time chunks behind the scenes, which keeps inserts and queries fast as data grows. Compression shrinks old data dramatically, and continuous aggregates maintain rollups incrementally.

Because it is an extension, you keep SQL, joins, and the whole Postgres ecosystem, which is a big advantage over dedicated time-series stores for metrics, IoT readings, and financial ticks.

The company behind it, formerly Timescale, now operates as TigerData. Parts of the code are under the source-available Timescale License rather than Apache-2.0, and some features are limited on managed Postgres from other providers. For very high ingest volumes or heavy analytics, ClickHouse may be a better fit.
