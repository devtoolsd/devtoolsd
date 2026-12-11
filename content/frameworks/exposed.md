---
name: Exposed
slug: exposed
rank: 44
language: kotlin
description: JetBrains' lightweight SQL library for Kotlin with a typesafe DSL and a DAO API that makes database access feel like Kotlin code.
logo: https://github.com/JetBrains.png?size=96
website: https://www.jetbrains.com/exposed
github: JetBrains/Exposed
year: 2016
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [kotlin, orm, sql, dsl, jetbrains]
related_frameworks: [ktor, hibernate, spring-boot]
features:
  - "Typesafe SQL DSL"
  - "DAO layer for entity mapping"
  - "Supports PostgreSQL, MySQL, SQLite, and others"
  - "Coroutine-friendly APIs"
install:
  gradle: "org.jetbrains.exposed:exposed-core"
---

Exposed gives Kotlin developers a more idiomatic way to write queries than JDBC strings. You define tables as objects and compose queries with a DSL, or use entities in the DAO style.

It is a natural companion to Ktor. It is less feature-rich than Hibernate, which suits teams that prefer something smaller and more explicit.
