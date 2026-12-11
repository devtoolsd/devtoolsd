---
name: Litestream
slug: litestream
rank: 56
website: https://litestream.io
description: Streams SQLite changes to object storage in real time, giving cheap continuous backups and point-in-time restore for single-server apps.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: benbjohnson/litestream
docs_url: https://litestream.io/getting-started
categories: [database-tools, databases]
tags: [sqlite, backup, replication, s3, go]
platforms: [linux, macos, windows]
languages: [go]
language: go
features:
  - Continuously replicates the SQLite write-ahead log
  - Targets S3, GCS, Azure, and SFTP
  - Restore to any point in time
  - Runs as a sidecar process
install: |
  brew install litestream
---

Litestream made SQLite practical for small production services by solving backups. It watches the database's WAL file and streams changes to cheap object storage, so you can recover after a lost server with seconds of data loss at most.

Combined with an app running on one machine, it gives a very simple stack. It is for disaster recovery, not for serving reads from multiple replicas, which is the territory of LiteFS and Turso.
