---
name: pgx
slug: pgx
rank: 62
language: go
description: PostgreSQL driver and toolkit for Go with connection pooling, native protocol support, and rich type handling.
website: https://github.com/jackc/pgx
github: jackc/pgx
year: 2013
pricing: free
open_source: true
license: MIT
library_type: database
tags: [postgresql, driver, go, pooling, database]
frameworks: []
related_libraries: [gorm]
---

pgx talks to PostgreSQL directly and supports features the generic `database/sql` interface hides, such as COPY, LISTEN and NOTIFY, batch queries, and detailed type mapping for arrays, JSON, and ranges. Its `pgxpool` package manages connections.

It is faster and more capable than the older `lib/pq` driver, which is in maintenance mode, and tools like sqlc generate code that targets it.

If you use only Postgres, it is the driver to choose. Wrap it behind your own interfaces if you want to keep database choices flexible. GORM can use it underneath as well.
