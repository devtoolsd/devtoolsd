---
name: redis-py
slug: redis-py
rank: 62
language: python
description: Official Python client for Redis and Valkey, with sync and async interfaces, connection pooling, pipelines, and support for modules.
logo: https://github.com/redis.png?size=96
website: https://redis.readthedocs.io
github: redis/redis-py
year: 2010
pricing: free
open_source: true
license: MIT
library_type: database
tags: [redis, valkey, client, cache, python]
frameworks: [django, fastapi]
related_libraries: [celery]
---

redis-py talks to Redis for caching, queues, and pub/sub. It offers a thin mapping of commands plus helpers such as pipelines and pub/sub objects, and works with Valkey too.

Always set timeouts and use a connection pool in web apps. Celery and many frameworks rely on it.
