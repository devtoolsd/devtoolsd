---
name: SeaORM
slug: sea-orm
rank: 44
language: rust
description: Async, dynamic ORM for Rust built on SQLx, with entity generation, relations, migrations, and a friendly API.
logo: https://github.com/SeaQL.png?size=96
website: https://www.sea-ql.org/SeaORM
github: SeaQL/sea-orm
year: 2021
pricing: free
open_source: true
license: MIT OR Apache-2.0
tool_type: data
tags: [rust, orm, async, sqlx, migrations]
related_frameworks: [diesel, axum]
features:
  - "Entity generation from an existing database"
  - "Active Record-style and query builder APIs"
  - "Built-in migration tool"
  - "Works with Axum and Actix"
install:
  cargo: "cargo add sea-orm"
---

SeaORM suits developers who want an ORM experience in async Rust. You generate entities from a database, load relations, and build queries without writing raw SQL.

Compared with Diesel it favors flexibility over compile-time guarantees. A companion project, SeaQuery, provides the query builder underneath.
