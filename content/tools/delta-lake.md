---
name: Delta Lake
slug: delta-lake
rank: 46
website: https://delta.io
description: Open-source storage layer from Databricks that brings ACID transactions and versioning to Parquet data lakes.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: delta-io/delta
logo: https://github.com/delta-io.png?size=96
docs_url: https://docs.delta.io
categories: [data-engineering, databases]
tags: [table-format, lakehouse, spark, acid, parquet]
platforms: [linux, macos, windows]
company: Databricks
languages: [scala]
language: scala
features:
  - Transaction log gives ACID guarantees
  - Time travel and schema enforcement
  - Streaming and batch on the same table
  - Readers for Spark, Rust, Python, and others
install: |
  pip install deltalake
---

Delta Lake adds a transaction log next to your Parquet files so many writers and readers can work without corrupting each other. It is the default table format inside Databricks and is hosted by the Linux Foundation.

The delta-rs library lets you read and write Delta tables from Python or Rust without Spark. Iceberg competes for the same role, and the two formats are drifting closer through compatibility layers.
