---
name: pgAdmin
slug: pgadmin
rank: 54
website: https://www.pgadmin.org
description: Official open-source administration and development platform for PostgreSQL, available as a desktop app or web server.
tool_type: cli
pricing: free
open_source: true
license: PostgreSQL
github: pgadmin-org/pgadmin4
logo: https://github.com/pgadmin-org.png?size=96
docs_url: https://www.pgadmin.org/docs
categories: [database-tools]

tags: [postgresql, gui, administration, python, web]
platforms: [windows, macos, linux, web]
languages: [python]
language: python
features:
  - Query tool with explain plan visualization
  - Browse and edit schemas, roles, and extensions
  - Backup and restore dialogs
  - Run as a desktop app or a shared web service
install: |
  brew install --cask pgadmin4
---

pgAdmin is the tool most people meet first when learning PostgreSQL. It exposes nearly every administrative function through dialogs, from creating roles and extensions to scheduling jobs, and its query tool can render execution plans graphically.

It can run on your desktop or as a web application shared by a team, and it is maintained within the Postgres community.

The interface is functional rather than slick, and it focuses only on Postgres. Developers who prefer a streamlined experience often use DBeaver, TablePlus, or DataGrip, but for administration tasks pgAdmin remains thorough and free.
