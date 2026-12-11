---
name: Valkey
slug: valkey
rank: 66
website: https://valkey.io
description: Linux Foundation's open-source fork of Redis, a BSD-licensed in-memory data store backed by AWS, Google, and others.
tool_type: database
pricing: free
open_source: true
license: BSD-3-Clause
github: valkey-io/valkey
logo: https://github.com/valkey-io.png?size=96
docs_url: https://valkey.io/docs
categories: [databases]

tags: [cache, key-value, redis-fork, in-memory, linux-foundation]
platforms: [linux, macos]
languages: [c]
language: c
features:
  - Drop-in compatible with Redis OSS 7.2 clients
  - Strings, hashes, lists, sets, and sorted sets
  - Multithreaded I/O improvements
  - Offered by major clouds as a managed service
install: |
  brew install valkey
---

Valkey exists because Redis changed its license in March 2024 from BSD to a pair of source-available licenses. Within weeks, contributors from AWS, Google Cloud, Oracle, and others forked the last BSD version under the Linux Foundation and called it Valkey. The project keeps wire compatibility, so existing clients and commands work.

Managed offerings such as Amazon ElastiCache and Google Memorystore now support it, often at lower prices than Redis. Valkey has added its own performance work, including better multithreading.

Redis later added an AGPL option with version 8, which eased some concerns, but the two projects continue to go separate ways. For a new deployment with no need for Redis-specific modules, Valkey is a safe, permissively licensed choice.
