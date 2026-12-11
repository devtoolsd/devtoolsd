---
name: psycopg
slug: psycopg
rank: 60
language: python
description: Most popular PostgreSQL adapter for Python, with version 3 adding async support, server-side binding, and efficient COPY and pipeline modes.
logo: https://github.com/psycopg.png?size=96
website: https://www.psycopg.org
github: psycopg/psycopg
year: 2010
pricing: free
open_source: true
license: LGPL-3.0
library_type: database
tags: [postgresql, driver, async, python, sql]
frameworks: [django, fastapi]
related_libraries: []
---

Psycopg connects Python to PostgreSQL and exposes its features such as COPY, notifications, and rich type adaptation. Version 3 is a rewrite with native async, connection pools, and better typing.

Django and SQLAlchemy use it underneath. For raw async performance, asyncpg is an alternative, while psycopg offers more complete feature coverage.
