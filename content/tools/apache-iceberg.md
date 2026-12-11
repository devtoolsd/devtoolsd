---
name: Apache Iceberg
slug: apache-iceberg
rank: 56
website: https://iceberg.apache.org
description: Open table format for huge analytic datasets that adds schema evolution, time travel, and ACID transactions on top of files in object storage.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: apache/iceberg
logo: https://github.com/apache.png?size=96
docs_url: https://iceberg.apache.org/docs/latest
categories: [data-engineering, databases]
tags: [table-format, lakehouse, parquet, spark, trino]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Hidden partitioning and partition evolution
  - Snapshots for time travel and rollback
  - Works with Spark, Flink, Trino, Snowflake, and more
  - Catalog standards such as the REST catalog
---

Iceberg turns a pile of Parquet files into a table with transactions. It tracks which files make up each version of the table, so engines can read consistently, evolve schemas safely, and travel back in time.

Many vendors now support it, which makes it a common way to avoid lock-in to one warehouse. It is infrastructure for data teams, and you rarely touch it directly except through engines and catalogs.
