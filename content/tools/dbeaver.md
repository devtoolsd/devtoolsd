---
name: DBeaver
slug: dbeaver
rank: 76
website: https://dbeaver.io
description: Free universal database client that connects to almost any SQL or NoSQL database with a graphical interface.
tool_type: cli
pricing: freemium
open_source: true
license: Apache-2.0
github: dbeaver/dbeaver
logo: https://github.com/dbeaver.png?size=96
docs_url: https://dbeaver.com/docs/dbeaver
categories: [database-tools]

tags: [sql, gui, client, database, java]
platforms: [windows, macos, linux]
languages: [java]
language: java
features:
  - Supports hundreds of databases through JDBC drivers
  - SQL editor with autocomplete and formatting
  - ER diagrams, data export, and data editing
  - SSH tunneling
install: |
  brew install --cask dbeaver-community
---

DBeaver is the Swiss Army knife for people who work with several databases. One application connects to Postgres, MySQL, SQLite, SQL Server, Oracle, MongoDB, and many others, with a capable SQL editor, schema browser, ER diagrams, and data import and export tools.

The community edition is free and open source, while paid editions add NoSQL support, cloud features, and extra tooling. It is built on Eclipse and Java, so it is not the lightest app.

If you only use one database, a specialized tool such as pgAdmin, TablePlus, or DataGrip may feel nicer. For consultants and analysts who move between engines, having a single familiar interface is worth the heft.
