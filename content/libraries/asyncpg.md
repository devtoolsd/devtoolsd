---
name: asyncpg
slug: asyncpg
rank: 54
language: python
description: Fast PostgreSQL client for asyncio that implements the protocol directly and is designed for high-throughput applications.
logo: https://github.com/MagicStack.png?size=96
website: https://magicstack.github.io/asyncpg
github: MagicStack/asyncpg
year: 2016
pricing: free
open_source: true
license: Apache-2.0
library_type: database
tags: [postgresql, asyncio, driver, performance, python]
frameworks: [fastapi, starlette]
related_libraries: [psycopg]
---

asyncpg skips the standard DB-API and speaks the Postgres binary protocol natively, which makes it one of the fastest Python drivers. It supports prepared statements, pools, and custom type codecs.

Its API differs from the DB-API, so some tools need adapters. It suits async web services that spend most of their time querying Postgres.
