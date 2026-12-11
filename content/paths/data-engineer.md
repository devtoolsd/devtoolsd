---
name: Data Engineer
slug: data-engineer
rank: 76
description: Move and model data reliably with SQL, Python, orchestration, a warehouse, and transformation tools.
language: python
level: intermediate
duration: "~5 months"
tags: [data-engineering, sql, python, etl, analytics]
steps:
  - type: language
    slug: sql
    note: The most important skill in data work. Learn joins, windows, and query plans.
  - type: framework
    slug: pandas
    note: The standard for exploring and cleaning tabular data in Python.
  - type: framework
    slug: polars
    note: A faster alternative worth knowing for larger datasets.
  - type: tool
    slug: duckdb
    note: Analytical SQL on your laptop, ideal for learning and prototyping.
  - type: framework
    slug: dbt
    note: Transform data in the warehouse with tested SQL models.
  - type: framework
    slug: airflow
    note: Schedule and monitor pipelines.
  - type: tool
    slug: clickhouse
    note: A columnar database for large analytical queries.
  - type: book
    slug: designing-data-intensive-applications
    note: The foundations behind every data system you will use.
---

Data engineering is about making data trustworthy and available. The path starts with SQL and Python, then uses DuckDB to practice analytics without setting up servers, and adds dbt and an orchestrator to build repeatable pipelines.

A good project loads real data from an API or a public dataset, models it in layers, tests it, and serves a dashboard. Add quality checks and alerts so you find problems before your users do.

Finish with Designing Data-Intensive Applications. It explains why tools behave the way they do, which helps you choose between them.
