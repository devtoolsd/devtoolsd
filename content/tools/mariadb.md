---
name: MariaDB
slug: mariadb
rank: 64
website: https://mariadb.org
description: Community-developed fork of MySQL created by its original author, a drop-in replacement in many Linux distributions.
tool_type: database
pricing: freemium
open_source: true
license: GPL-2.0
github: MariaDB/server
logo: https://github.com/MariaDB.png?size=96
docs_url: https://mariadb.com/kb/en
categories: [databases]

tags: [sql, relational, mysql-fork, innodb, open-source]
platforms: [linux, macos, windows]
company: MariaDB
languages: [cpp]
language: cpp
features:
  - Compatible with MySQL clients and most schemas
  - Additional storage engines and optimizer improvements
  - Temporal tables and sequences
  - Galera Cluster for synchronous multi-primary replication
install: |
  brew install mariadb
---

Michael "Monty" Widenius, who created MySQL, started MariaDB in 2009 after Oracle's purchase of Sun put the original's future in question. It stayed compatible with MySQL for years, so many Linux distributions switched their default package to it, and an app written for one often runs on the other.

Over time the two diverged. MariaDB added system-versioned tables, sequences, and the Galera multi-primary cluster, while MySQL moved on with its own features. Check compatibility before assuming a migration is trivial, especially for newer JSON and replication features.

It is a good option when you want a fully open governance model and the familiar MySQL experience. A commercial company, MariaDB plc, funds development, and a separate foundation supports the open-source project.
