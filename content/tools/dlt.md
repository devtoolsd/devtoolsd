---
name: dlt
slug: dlt
rank: 40
website: https://dlthub.com
description: Open-source Python library for loading data from APIs, files, and databases into warehouses, with schema inference and incremental loading.
tool_type: database
pricing: free
open_source: true
license: Apache-2.0
github: dlt-hub/dlt
logo: https://github.com/dlt-hub.png?size=96
docs_url: https://dlthub.com/docs
categories: [data-engineering]
tags: [elt, python, pipelines, schema, loading]
platforms: [linux, macos, windows]
company: dltHub
languages: [python]
language: python
features:
  - Write a pipeline as a Python generator
  - Infers and evolves schemas automatically
  - Destinations include DuckDB, BigQuery, Snowflake, and Postgres
  - Runs in any Python environment, including Airflow
install: |
  pip install dlt
---

dlt, for data load tool, keeps ingestion in ordinary Python. You write a function that yields records from an API, and dlt normalizes nested JSON, creates tables, and loads them incrementally.

It sits well in a lightweight stack with DuckDB and dbt, and avoids running a separate platform. For many sources, you may still prefer prebuilt connectors from Airbyte.
