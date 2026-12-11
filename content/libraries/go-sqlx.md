---
name: sqlx for Go
slug: go-sqlx
rank: 52
language: go
description: Extensions to Go's database/sql that scan rows into structs, support named queries, and reduce boilerplate while staying close to SQL.
website: https://jmoiron.github.io/sqlx
github: jmoiron/sqlx
year: 2013
pricing: free
open_source: true
license: MIT
library_type: database
tags: [sql, database, go, struct-scanning, named-queries]
frameworks: [gin, echo]
related_libraries: [pgx, gorm]
---

sqlx keeps you writing SQL but removes the tedious row scanning. You call `db.Select(&users, query)` and the result fills a slice of structs.

It is a gentle step up from `database/sql`, popular among developers who dislike ORMs. For type-checked queries, sqlc goes further.
