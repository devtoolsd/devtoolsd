---
name: Litestar
slug: litestar
rank: 40
language: python
description: ASGI framework with a clear structure, built-in dependency injection, DTOs, and automatic OpenAPI documentation, formerly called Starlite.
logo: https://github.com/litestar-org.png?size=96
website: https://litestar.dev
github: litestar-org/litestar
year: 2022
pricing: free
open_source: true
license: MIT
tool_type: web
tags: [python, asgi, api, openapi, async]
related_frameworks: [fastapi, starlette, flask]
features:
  - "Class-based controllers and dependency injection"
  - "Data transfer objects that shape inputs and outputs"
  - "Built-in OpenAPI schema and docs"
  - "Plugins for SQLAlchemy and Pydantic"
install:
  pip: "pip install litestar"
---

Litestar targets teams that like FastAPI's speed and typing but want more structure for larger services. Controllers, guards, and DTOs give codebases a consistent shape, and it works with Pydantic, msgspec, and attrs.

The community is smaller than FastAPI's, with fewer tutorials and integrations. It is a good fit for developers who prefer explicit architecture over minimal routing.
