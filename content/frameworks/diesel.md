---
name: Diesel
slug: diesel
rank: 54
language: rust
description: Safe, extensible ORM and query builder for Rust that checks queries at compile time, supporting PostgreSQL, MySQL, and SQLite.
logo: https://github.com/diesel-rs.png?size=96
website: https://diesel.rs
github: diesel-rs/diesel
year: 2015
pricing: free
open_source: true
license: MIT OR Apache-2.0
tool_type: data
tags: [rust, orm, sql, query-builder, migrations]
related_frameworks: [sea-orm, axum, actix-web]
features:
  - "Compile-time checked queries"
  - "Schema generated from your database"
  - "Migrations with a CLI"
  - "Works with synchronous connections, with async wrappers"
install:
  cargo: "cargo add diesel"
---

Diesel makes invalid SQL a compile error. You describe or generate your schema, then write queries using a DSL that the compiler verifies against it.

It is synchronous at its core, so async applications use diesel-async or a pool in a thread. SeaORM and SQLx are alternatives with async-first designs.
