---
name: SQLite
slug: sqlite
rank: 92
website: https://sqlite.org
description: Self-contained, serverless SQL database engine stored in a single file, and the most widely deployed database in the world.
tool_type: database
pricing: free
open_source: true
license: Public Domain
github: sqlite/sqlite
docs_url: https://sqlite.org/docs.html
categories: [databases]

tags: [sql, embedded, serverless, single-file, c]
platforms: [linux, macos, windows, web]
languages: [c]
language: c
features:
  - Entire database lives in one cross-platform file
  - Zero configuration and no server process
  - ACID transactions and a full SQL dialect
  - WAL mode for concurrent readers
  - Runs in browsers, phones, and embedded devices
install: |
  brew install sqlite
---

SQLite is a library, not a server. Your program opens a file, runs SQL against it, and that is the whole architecture. D. Richard Hipp built it in 2000, and today it lives in every smartphone, web browser, and a countless number of applications, which makes it the most deployed database ever.

For years it was considered a toy for prototypes, but that view has faded. With WAL mode and a fast SSD, a single SQLite file can serve a surprising amount of traffic, and tools like Litestream and Turso handle replication and backups. Frameworks such as Rails now support it for production use.

Its limits are concurrency for writes and the lack of network access, so it suits apps with one server or one user at a time. Its test suite is legendary, and the code is placed in the public domain. When in doubt about whether you need a database server, ask whether SQLite would do.
