---
name: sqlc
slug: sqlc
rank: 54
website: https://sqlc.dev
description: Generates type-safe code from SQL queries, so you write plain SQL and get Go, Python, or TypeScript functions.
tool_type: cli
pricing: free
open_source: true
license: MIT
github: sqlc-dev/sqlc
logo: https://github.com/sqlc-dev.png?size=96
docs_url: https://docs.sqlc.dev
categories: [database-tools]

tags: [sql, codegen, go, type-safe, orm-alternative]
platforms: [macos, linux, windows]
languages: [go]
language: go
features:
  - Reads your schema and queries and emits typed code
  - Compile-time checks for SQL errors
  - Supports PostgreSQL, MySQL, and SQLite
  - Plugins for additional languages
install: |
  brew install sqlc
---

sqlc takes the opposite approach to an ORM. You write real SQL in `.sql` files, give each query a name, and it generates type-safe functions in Go, TypeScript, or other languages, complete with structs matching your tables. If a query references a column that does not exist, generation fails before your code ever runs.

You keep the full power of SQL, with no query builder to learn, and the generated code is plain and easy to read.

It is strongest in the Go community and with PostgreSQL. Dynamic queries with optional filters are awkward, since each query is fixed text. For teams that like SQL and want safety without runtime magic, it is an excellent tool.
