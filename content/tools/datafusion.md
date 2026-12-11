---
name: Apache DataFusion
slug: datafusion
rank: 38
website: https://datafusion.apache.org
description: Extensible query engine written in Rust that uses Arrow in-memory format, and the foundation of several modern databases.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: apache/datafusion
logo: https://github.com/apache.png?size=96
docs_url: https://datafusion.apache.org/user-guide
categories: [data-engineering, databases]
tags: [query-engine, rust, arrow, sql, embedded]
platforms: [linux, macos, windows]
languages: [rust]
language: rust
features:
  - SQL and DataFrame APIs
  - Optimizer and vectorized execution
  - Reads Parquet, CSV, and JSON
  - Designed to be embedded and extended
install: |
  cargo add datafusion
---

DataFusion gives you the parts of a database engine, parser, planner, optimizer, and executor, as a Rust library. Companies use it to build their own query systems, and InfluxDB 3 is one well-known example.

You can also use it directly to run SQL on Parquet files. It is a strong choice for building data infrastructure in Rust, and an interesting counterpart to DuckDB for embedded analytics.
