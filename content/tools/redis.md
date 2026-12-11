---
name: Redis
slug: redis
rank: 90
website: https://redis.io
description: In-memory data structure store used as a cache, database, message broker, and streaming engine.
tool_type: database
pricing: freemium
open_source: true
license: RSALv2 / SSPLv1 / AGPL-3.0
github: redis/redis
docs_url: https://redis.io/docs
categories: [databases]
tags: [cache, nosql, pub-sub, streams, in-memory, key-value]
platforms: [linux, macos]
languages: [c]
language: c
frameworks: [django, laravel, express, rails]
featured: false
features:
  - Strings, hashes, lists, sets, sorted sets, and streams
  - Sub-millisecond reads and writes from memory
  - Persistence with snapshots and append-only logs
  - Pub/sub, transactions, and Lua scripting
  - Vector search and JSON in newer versions
install: |
  brew install redis
  # or use Docker
  docker run -p 6379:6379 redis
---

Redis keeps data in memory and exposes it through a small set of data structures, which is why it became the standard answer to caching, rate limiting, leaderboards, session storage, and job queues. Because operations are so fast, adding a Redis cache in front of a database often fixes performance problems with a few lines of code.

Its licensing changed in 2024 when the project moved from BSD to the source-available RSALv2 and SSPLv1, and in 2025 an AGPL-3.0 option returned with version 8. The change led the Linux Foundation, with support from major cloud providers, to fork the last BSD version as Valkey. The two remain largely compatible, so check which one your cloud provider and your legal team prefer.

Remember that memory is limited and expensive, so set eviction policies and expiry times. Redis is not a replacement for a durable primary database, though with persistence enabled it can hold data that you can afford to rebuild.
