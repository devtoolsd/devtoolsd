---
name: dbt
slug: dbt
rank: 78
language: python
description: Transformation tool that lets analysts build, test, and document data models in a warehouse using SQL and version control.
logo: https://github.com/dbt-labs.png?size=96
website: https://www.getdbt.com
github: dbt-labs/dbt
year: 2016
pricing: freemium
open_source: true
license: Apache-2.0
tool_type: data
tags: [analytics-engineering, sql, data-warehouse, testing, python]
related_frameworks: [airflow, dagster, apache-spark]
features:
  - "SQL SELECT statements become tables and views"
  - "Dependency graph built with ref()"
  - "Tests for uniqueness, nulls, and custom checks"
  - "Auto-generated documentation and lineage"
install:
  pip: "pip install dbt-core dbt-postgres"
---

dbt brought software engineering habits to analytics. You write a SELECT statement per model, reference other models with `ref()`, and dbt figures out the build order, runs everything in your warehouse, and tests the results. The whole project lives in Git, with code review and CI like any other codebase.

Documentation and lineage graphs are generated from the project, which answers the perennial question of where a number came from. It works with Snowflake, BigQuery, Redshift, Databricks, Postgres, and more.

Fivetran and dbt Labs merged in 2026, which put the transformation and ingestion tools under one company. dbt Core is open source, and dbt Labs sells a hosted platform with scheduling and a semantic layer. It is a transformation tool, not an orchestrator or an ingestion tool, so most teams pair it with Airflow, Dagster, or a managed scheduler.
