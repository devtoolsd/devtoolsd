---
name: Memcached
slug: memcached
rank: 54
website: https://memcached.org
description: Simple, fast, distributed in-memory key-value cache that has speeded up web applications since 2003.
tool_type: database
pricing: free
open_source: true
license: BSD-3-Clause
github: memcached/memcached
logo: https://github.com/memcached.png?size=96
docs_url: https://docs.memcached.org
categories: [databases]

tags: [cache, key-value, in-memory, distributed, c]
platforms: [linux, macos]
languages: [c]
language: c
features:
  - Plain key-value storage with expiration
  - Multithreaded and very low overhead
  - Clients in virtually every language
  - Clients shard keys across servers
install: |
  brew install memcached
---

Memcached came out of LiveJournal in 2003 and taught a generation of developers that putting a cache in front of the database is the cheapest performance fix there is. It does one thing: store and retrieve values by key in memory, with expiration and least-recently-used eviction.

That narrow focus makes it fast and predictable. It has no persistence, no data structures beyond strings, and no clustering logic of its own, since clients choose which server holds each key.

Redis and Valkey cover the same ground with more features, which is why they have taken most new projects. Memcached still shines for simple, high-volume caching where multithreaded efficiency matters, and it remains common in big web companies.
