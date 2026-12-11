---
name: pgcli
slug: pgcli
rank: 44
website: https://www.pgcli.com
description: Interactive PostgreSQL command-line client with autocompletion and syntax highlighting, a friendlier replacement for psql.
tool_type: cli
pricing: free
open_source: true
license: BSD-3-Clause
github: dbcli/pgcli
logo: https://github.com/dbcli.png?size=96
docs_url: https://www.pgcli.com
categories: [database-tools, cli-utilities]
tags: [postgresql, cli, autocomplete, python, sql]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Context-aware completion for tables and columns
  - Syntax highlighting and multiline editing
  - Pretty tables and named queries
  - Uses the same connection options as psql
install: |
  brew install pgcli
---

psql is powerful and spartan. pgcli keeps the same command set and adds suggestions as you type, so you can complete table and column names and see formatted output. It makes quick investigations much faster.

It is installed through Python and written by the same community that makes mycli and litecli. Keep psql handy for scripts and backup tools, and use pgcli for daily exploration.
