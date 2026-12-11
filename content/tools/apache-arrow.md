---
name: Apache Arrow
slug: apache-arrow
rank: 64
website: https://arrow.apache.org
description: Language-independent columnar in-memory data format and libraries that let systems share data without copying or conversion.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: apache/arrow
logo: https://github.com/apache.png?size=96
docs_url: https://arrow.apache.org/docs
categories: [data-engineering]
tags: [columnar, in-memory, zero-copy, data-format, interop]
platforms: [linux, macos, windows]
languages: [cpp]
language: cpp
features:
  - Standard columnar memory layout
  - Libraries for C++, Python, Rust, Java, Go, and more
  - Flight for fast data transfer over gRPC
  - Underpins pandas, Polars, DuckDB, and Spark integrations
install: |
  pip install pyarrow
---

Arrow defines how a table of data should sit in memory so that different programs can read the same buffers with no conversion. That removed a lot of serialization overhead between Python, Rust, databases, and query engines.

You usually meet it indirectly, through Polars, DuckDB, or Parquet readers. Understanding it helps explain why modern data tools interoperate so well, and why moving a dataframe between them is often nearly free.
