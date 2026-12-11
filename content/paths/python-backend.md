---
name: Python Backend Developer
slug: python-backend
rank: 80
description: Build and deploy production APIs in Python with FastAPI, PostgreSQL, tests, and containers.
language: python
level: beginner
duration: "~4 months"
tags: [python, backend, api, fastapi, postgresql]
steps:
  - type: course
    slug: cs50p
    note: Solid Python fundamentals with automatic feedback.
  - type: tool
    slug: uv
    note: Manage Python versions, virtual environments, and dependencies in one fast tool.
  - type: framework
    slug: fastapi
    note: Typed, async APIs with automatic OpenAPI documentation.
  - type: tool
    slug: postgresql
    note: The relational database most Python backends use in production.
  - type: framework
    slug: sqlalchemy
    note: The standard ORM and SQL toolkit for Python.
  - type: framework
    slug: pytest
    note: Write tests as plain functions with fixtures and parametrization.
  - type: tool
    slug: docker
    note: Package the service so it runs the same on every machine.
  - type: tool
    slug: github-actions
    note: Run tests and linting on every push.
  - type: book
    slug: fluent-python
    note: Deepen your Python once you have built a few services.
---

This path takes you from writing scripts to shipping a service. You learn the language, then FastAPI for the web layer, PostgreSQL for data, and the tooling that professional teams expect: tests, linting, containers, and CI.

Build one project that grows with you, such as a task or inventory API. Add authentication, migrations, background jobs, and deployment as you go, so each new tool solves a real need.

Once the basics feel comfortable, explore caching with Redis, queues with Celery, and observability with OpenTelemetry. They are natural next steps and appear in the FastAPI and AI agent stacks.
