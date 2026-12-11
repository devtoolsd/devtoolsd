---
name: DuckDB
slug: duckdb
rank: 86
website: https://duckdb.org
description: In-process analytical SQL database that queries Parquet, CSV, and JSON files directly, often called the SQLite of analytics.
tool_type: database
pricing: free
open_source: true
license: MIT
github: duckdb/duckdb
logo: https://github.com/duckdb.png?size=96
docs_url: https://duckdb.org/docs
categories: [databases, data-engineering]

tags: [olap, analytics, embedded, parquet, sql]
platforms: [linux, macos, windows, web]
languages: [cpp]
language: cpp
features:
  - Columnar, vectorized engine in a library with no server
  - Reads Parquet, CSV, JSON, and remote files over HTTP and S3
  - Python, R, Node.js, Java, and CLI interfaces
  - Extensions for spatial data, full-text search, and more
  - Works with pandas and Polars dataframes
install: |
  brew install duckdb
---

DuckDB lets you run fast analytical SQL on your laptop with nothing to set up. Point it at a pile of CSV or Parquet files, even ones sitting in S3, and write a GROUP BY. A single machine often handles datasets of tens or hundreds of gigabytes in seconds, which changes what is worth sending to a cluster.

It embeds in Python, R, and other languages, and queries pandas or Polars dataframes in place. Extensions add spatial queries, full-text search, and connections to Postgres and others. A browser build runs via WebAssembly.

It is designed for analysis, not for serving many concurrent transactional writes. Use Postgres or SQLite for application data and DuckDB for reporting, exploration, and data pipelines. Many data teams now reach for it before Spark.
