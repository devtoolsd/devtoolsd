---
name: TiDB
slug: tidb
rank: 44
website: https://www.pingcap.com/tidb
description: MySQL-compatible distributed SQL database that handles both transactional and analytical workloads.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: pingcap/tidb
logo: https://github.com/pingcap.png?size=96
docs_url: https://docs.pingcap.com/tidb/stable
categories: [databases]

tags: [sql, distributed, mysql-compatible, htap, go]
platforms: [linux]
company: PingCAP
languages: [go]
language: go
features:
  - MySQL protocol and syntax compatibility
  - Horizontal scaling by adding nodes
  - TiKV row store with TiFlash columnar replicas
  - TiDB Cloud with a serverless tier
install: |
  curl --proto '=https' --tlsv1.2 -sSf https://tiup-mirrors.pingcap.com/install.sh | sh
---

TiDB splits compute from storage so you can scale each independently. Data lives in TiKV, a distributed key-value store, with optional TiFlash replicas that keep a columnar copy for analytical queries. That hybrid design allows running reports against fresh data without a separate warehouse.

It speaks the MySQL protocol, which eases migration from a sharded MySQL fleet. It is popular in Asia and in companies with very large datasets.

Operating a TiDB cluster involves several components and real expertise, though the cloud service hides much of it. For databases under a terabyte, a well-tuned MySQL or Postgres is simpler and cheaper.
