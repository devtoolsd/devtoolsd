---
name: Flyway
slug: flyway
rank: 50
website: https://www.red-gate.com/products/flyway
description: Database migration tool that applies versioned SQL scripts in order, with a command line, Java API, and plugins for build tools.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: flyway/flyway
logo: https://github.com/flyway.png?size=96
docs_url: https://documentation.red-gate.com/flyway
categories: [database-tools]
tags: [migrations, sql, java, schema, ci]
platforms: [macos, linux, windows]
company: Redgate
languages: [java]
language: java
features:
  - Versioned and repeatable SQL migrations
  - Tracks applied scripts in a history table
  - CLI, Maven, Gradle, and Docker usage
  - Community edition is Apache-2.0
install: |
  brew install flyway
---

Flyway keeps schema changes in numbered SQL files like `V3__add_orders.sql` and applies the pending ones to each environment, recording what ran. It is common in Java and Spring projects and works with most relational databases.

Redgate owns it, with paid editions that add features such as undo scripts and drift reports. Liquibase is the main alternative, with XML or YAML change sets.
