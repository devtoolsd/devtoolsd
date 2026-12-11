---
name: SQLx
slug: sqlx
rank: 68
language: rust
description: Async SQL toolkit for Rust with compile-time checked queries against your real database, and no DSL.
logo: https://github.com/transact-rs.png?size=96
website: https://github.com/transact-rs/sqlx
github: transact-rs/sqlx
year: 2019
pricing: free
open_source: true
license: MIT OR Apache-2.0
library_type: database
tags: [sql, database, rust, async, postgres]
frameworks: [axum, actix-web]
related_libraries: [serde, tokio]
---

SQLx is not an ORM. You write SQL strings, and the `query!` macro connects to your development database at compile time to verify the query and infer the types of its result, so a typo in a column name is a compiler error, not a runtime surprise.

It supports Postgres, MySQL, and SQLite, with pooling and migrations built in, and runs on Tokio.

The compile-time checks need a database available during builds, which can be handled with an offline mode that stores query metadata in your repository. If you prefer an ORM-style API, SeaORM and Diesel are alternatives. SQLx suits people who like plain SQL.
