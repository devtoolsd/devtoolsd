---
name: SurrealDB
slug: surrealdb
rank: 44
website: https://surrealdb.com
description: Multi-model database written in Rust that combines documents, graphs, and relational queries in one engine with its own SQL-like language.
tool_type: database
pricing: freemium
open_source: true
license: BUSL-1.1
github: surrealdb/surrealdb
logo: https://github.com/surrealdb.png?size=96
docs_url: https://surrealdb.com/docs
categories: [databases]

tags: [multi-model, graph, document, rust, realtime]
platforms: [linux, macos, windows, web]
languages: [rust]
language: rust
features:
  - SurrealQL with graph traversal and record links
  - Live queries and change feeds
  - Built-in authentication and row-level permissions
  - Embeddable or server mode, with WebAssembly build
install: |
  curl -sSf https://install.surrealdb.com | sh
---

SurrealDB tries to be several databases at once. You can store documents, link records as a graph, run relational-style queries, and subscribe to live changes, all through one query language that feels like SQL with extra features. It includes authentication and permissions, so a front end can talk to it directly.

It can run embedded, as a server, or in the browser through WebAssembly, and the pitch is that it replaces a pile of separate services for small to medium apps.

The ambition is both its attraction and its risk. It is younger than the databases it hopes to replace, and its Business Source License limits some commercial uses until the code converts to an open license after a few years. Evaluate carefully before putting critical data in it.
