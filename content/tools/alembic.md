---
name: Alembic
slug: alembic
rank: 56
website: https://alembic.sqlalchemy.org
description: Database migration tool for SQLAlchemy that generates versioned migration scripts from model changes and applies them.
tool_type: database
pricing: free
open_source: true
license: MIT
github: sqlalchemy/alembic
logo: https://github.com/sqlalchemy.png?size=96
docs_url: https://alembic.sqlalchemy.org/en/latest
categories: [database-tools]
tags: [migrations, python, sqlalchemy, schema, postgres]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Autogenerates migrations by comparing models to the database
  - Linear or branching revision history
  - Offline mode that outputs SQL
  - Works with any database SQLAlchemy supports
install: |
  pip install alembic
---

If you use SQLAlchemy, Alembic is how your schema evolves. Run `alembic revision --autogenerate`, review the script it writes, and `alembic upgrade head` applies it. Each revision links to the previous one, giving a history you can walk back.

Autogenerate misses some changes, such as renames, so always read the generated file. FastAPI projects use it routinely, and Django has its own built-in migration system.
