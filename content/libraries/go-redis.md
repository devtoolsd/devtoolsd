---
name: go-redis
slug: go-redis
rank: 56
language: go
description: Official Redis client for Go with support for clusters, pipelines, pub/sub, and Valkey, plus built-in observability hooks.
logo: https://github.com/redis.png?size=96
website: https://redis.uptrace.dev
github: redis/go-redis
year: 2013
pricing: free
open_source: true
license: BSD-2-Clause
library_type: database
tags: [redis, valkey, client, go, cache]
frameworks: [gin, echo, fiber]
related_libraries: [pgx]
---

go-redis is the standard way Go services use Redis. It supports connection pooling, transactions, Lua scripting, and cluster mode, with context-aware calls.

Set deadlines through contexts to avoid hung requests. Its maintainers moved the repository under the Redis organization, so import paths changed over time.
