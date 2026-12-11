---
name: Apache Parquet
slug: apache-parquet
rank: 56
website: https://parquet.apache.org
description: Columnar file format for analytics that stores data compressed by column, widely used across data lakes and query engines.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: apache/parquet-format
logo: https://github.com/apache.png?size=96
docs_url: https://parquet.apache.org/docs
categories: [data-engineering]
tags: [file-format, columnar, compression, analytics, data-lake]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Column-oriented layout with efficient compression
  - Predicate pushdown and column pruning
  - Supports nested data
  - Read by Spark, DuckDB, Pandas, Trino, and BigQuery
---

Parquet stores each column together, which means queries that read a few fields skip the rest, and compression works better because similar values sit side by side. It has become the default format for analytical data on disk.

CSV remains common for exchange, but Parquet files are smaller, faster, and carry a schema. Table formats such as Iceberg and Delta Lake add transactions on top of Parquet files.
