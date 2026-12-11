---
name: SQLModel
slug: sqlmodel
rank: 48
language: python
description: Library for working with SQL databases using Python models that are both SQLAlchemy tables and Pydantic schemas, created by the author of FastAPI.
logo: https://github.com/fastapi.png?size=96
website: https://sqlmodel.tiangolo.com
github: fastapi/sqlmodel
year: 2021
pricing: free
open_source: true
license: MIT
tool_type: data
tags: [orm, sqlalchemy, pydantic, fastapi, python]
related_frameworks: [sqlalchemy, fastapi, pydantic-ai]
features:
  - "One class for table and API schema"
  - "Built on SQLAlchemy and Pydantic"
  - "Editor-friendly types"
  - "Works with Alembic migrations"
install:
  pip: "pip install sqlmodel"
---

SQLModel removes the duplication between database models and API schemas in FastAPI projects. A single class defines columns and validation, and you use it for both reads and writes.

It is a convenience layer, so you still need to understand SQLAlchemy for anything beyond the basics. Larger applications often separate the two layers again for clarity.
