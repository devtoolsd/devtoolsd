---
name: Datasette
slug: datasette
rank: 52
website: https://datasette.io
description: Tool for exploring and publishing SQLite databases as websites and JSON APIs, with plugins for charts, maps, and full-text search.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: simonw/datasette
docs_url: https://docs.datasette.io
categories: [database-tools, data-science]
tags: [sqlite, data-exploration, api, journalism, plugins]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Browse and query SQLite through a web interface
  - JSON API for every table and query
  - Plugin ecosystem including maps and visualizations
  - Deploy to cloud hosts with one command
install: |
  pip install datasette
---

Datasette started in a newsroom to share data with reporters and has grown into a general-purpose tool. Point it at a SQLite file and you get a browsable site with filters, facets, SQL queries, and a JSON API.

It is a great way to publish a dataset or explore a messy export. Simon Willison also builds companion tools like sqlite-utils and the `llm` CLI, which store results in SQLite for later analysis.
