---
name: MySQL
slug: mysql
rank: 88
website: https://www.mysql.com
description: Widely deployed open-source relational database, owned by Oracle, and the M in the LAMP stack.
tool_type: database
pricing: freemium
open_source: true
license: GPL-2.0
github: mysql/mysql-server
docs_url: https://dev.mysql.com/doc
categories: [databases]

tags: [sql, relational, innodb, lamp, oracle]
platforms: [linux, macos, windows]
company: Oracle
languages: [cpp]
language: cpp
features:
  - InnoDB storage engine with transactions and row-level locking
  - Replication and Group Replication for high availability
  - JSON column type and window functions
  - Huge hosting and tooling support
install: |
  brew install mysql
---

MySQL powered the early web, and it still sits behind a vast number of WordPress sites, Laravel applications, and legacy systems. It is a conventional relational database with InnoDB as its storage engine, strong replication tools, and a long record of being easy to run on cheap hosting.

Oracle has owned it since acquiring Sun in 2010, and that drove the creation of MariaDB, a community fork. The community edition is GPL licensed, with paid enterprise features available from Oracle. Managed versions exist on every cloud, and variants like Aurora MySQL and PlanetScale build on its protocol.

For new projects many developers now choose PostgreSQL, citing richer features and stricter behavior. MySQL remains perfectly capable, especially when your framework, host, or team already knows it. Pay attention to its SQL mode settings, since looser defaults have caused data surprises over the years.
