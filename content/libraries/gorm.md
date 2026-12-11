---
name: GORM
slug: gorm
rank: 72
language: go
description: Developer-friendly ORM for Go with associations, hooks, migrations, and support for several databases.
logo: https://github.com/go-gorm.png?size=96
website: https://gorm.io
github: go-gorm/gorm
year: 2013
pricing: free
open_source: true
license: MIT
library_type: database
tags: [orm, go, database, sql, migrations]
frameworks: [gin, echo, fiber]
related_libraries: [viper]
---

GORM brings a conventional ORM to Go: define a struct, call `db.Create`, `db.First`, or `db.Where(...).Find(...)`, and it generates SQL. Associations, hooks, transactions, and automatic migrations are built in, and drivers cover Postgres, MySQL, SQLite, and SQL Server.

It is the most widely used ORM in Go, and most web framework tutorials use it.

Go culture leans toward explicit SQL, so many teams prefer sqlc, pgx, or sqlx for clarity and performance. GORM's reflection and conventions can generate surprising queries. It is productive for CRUD-heavy applications when you keep an eye on the logs.
