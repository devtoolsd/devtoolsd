---
name: InfluxDB
slug: influxdb
rank: 52
website: https://www.influxdata.com
description: Time-series database for metrics and events, whose version 3 is rebuilt in Rust on Apache Arrow and DataFusion with SQL support.
tool_type: database
pricing: freemium
open_source: true
license: MIT OR Apache-2.0
github: influxdata/influxdb
logo: https://github.com/influxdata.png?size=96
docs_url: https://docs.influxdata.com
categories: [databases, monitoring]
tags: [time-series, metrics, iot, arrow, rust]
platforms: [linux, macos, windows]
company: InfluxData
languages: [rust]
language: rust
features:
  - Line protocol for writing metrics
  - SQL and InfluxQL queries in version 3
  - Telegraf agent collects data from many sources
  - Cloud and self-managed editions
install: |
  docker run -p 8181:8181 influxdb:3-core
---

InfluxDB was an early favorite for storing metrics and sensor data, with Telegraf for collection and Grafana for charts. Version 3 rewrote the engine in Rust on top of Arrow and Parquet, and returned SQL as a first-class query language.

The history of rewrites means older guides may describe versions 1 or 2 with different query languages. Check which version you are using. For Prometheus-style monitoring, VictoriaMetrics and Mimir are common alternatives.
