---
name: Trino
slug: trino
rank: 54
website: https://trino.io
description: Distributed SQL query engine for running fast analytics across many data sources, including data lakes, databases, and object storage.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: trinodb/trino
logo: https://github.com/trinodb.png?size=96
docs_url: https://trino.io/docs/current
categories: [data-engineering, databases]
tags: [sql, query-engine, federation, data-lake, presto]
platforms: [linux, macos]
languages: [java]
language: java
features:
  - Queries data where it lives with connectors
  - Federated joins across different systems
  - Works with Iceberg, Delta Lake, and Hive tables
  - Managed by Starburst and other vendors
install: |
  docker run -p 8080:8080 trinodb/trino
---

Trino, the project formerly called PrestoSQL, lets you write one SQL query that joins a table in PostgreSQL with files in S3. It is designed for interactive analytics on large datasets, with a coordinator and many workers.

It is often the SQL layer over an Iceberg-based data lake. You run it yourself or buy it as Starburst or Amazon Athena (which is based on it), and tuning memory and partitioning matters.
