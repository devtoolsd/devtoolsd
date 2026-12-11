---
name: NocoDB
slug: nocodb
rank: 44
website: https://nocodb.com
description: Open-source Airtable alternative that turns any SQL database into a spreadsheet-like interface with APIs, forms, and automation.
tool_type: platform
pricing: freemium
open_source: true
github: nocodb/nocodb
logo: https://github.com/nocodb.png?size=96
docs_url: https://docs.nocodb.com
categories: [cms, workflow-automation]
tags: [no-code, spreadsheet, database, airtable-alternative, self-hosted]
platforms: [web, linux]
languages: [typescript]
language: typescript
features:
  - Spreadsheet, kanban, gallery, and form views
  - Connects to MySQL, PostgreSQL, and SQLite
  - REST APIs and webhooks
  - Self-hosted with Docker
install: |
  docker run -d -p 8080:8080 nocodb/nocodb
---

NocoDB gives non-developers a friendly view of relational data. They can filter, sort, and edit rows like in a spreadsheet, build forms, and share views, while developers still have SQL access underneath.

It is handy for internal tools and quick data entry apps. Check the current license terms before building a business on it, and back up the database it connects to.
