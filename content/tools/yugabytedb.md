---
name: YugabyteDB
slug: yugabytedb
rank: 38
website: https://www.yugabyte.com
description: Distributed SQL database that reuses the PostgreSQL query layer on top of a horizontally scalable storage engine.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: yugabyte/yugabyte-db
logo: https://github.com/yugabyte.png?size=96
docs_url: https://docs.yugabyte.com
categories: [databases]

tags: [sql, distributed, postgres-compatible, multi-region, cassandra-api]
platforms: [linux, macos]
company: Yugabyte
languages: [cpp]
language: cpp
features:
  - PostgreSQL-compatible YSQL API
  - Cassandra-compatible YCQL API
  - Automatic sharding and replication
  - Geo-distributed deployments
install: |
  docker run -d --name yugabyte -p 5433:5433 yugabytedb/yugabyte:latest bin/yugabyted start --background=false
---

YugabyteDB reuses the actual PostgreSQL query layer, which gives it unusually high compatibility with Postgres features like extensions, stored procedures, and triggers, while data is stored in a distributed, replicated engine. It also offers a Cassandra-style API for workloads that prefer it.

You can run it across zones or regions and keep working when nodes fail. The core is Apache-2.0, with a managed cloud service on top.

The tradeoffs are the usual ones for distributed SQL: higher write latency than a single node and a real operations burden when self-hosting. It competes with CockroachDB and is most compelling when you need Postgres semantics together with horizontal scale.
