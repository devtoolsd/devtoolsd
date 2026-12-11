---
name: Great Expectations
slug: great-expectations
rank: 44
website: https://greatexpectations.io
description: Python framework for validating, documenting, and profiling data with declarative expectations, used to catch data quality problems early.
tool_type: testing
pricing: freemium
open_source: true
license: Apache-2.0
github: fivetran/great_expectations
logo: https://github.com/fivetran.png?size=96
docs_url: https://docs.greatexpectations.io
categories: [data-engineering, testing]
tags: [data-quality, validation, python, pipelines, testing]
platforms: [linux, macos, windows]
languages: [python]
language: python
features:
  - Expectations such as column values not null or within a range
  - Runs against pandas, Spark, and SQL databases
  - Generates data documentation
  - Integrates with Airflow, dbt, and others
install: |
  pip install great_expectations
---

Great Expectations lets you write tests for data: this column has no nulls, this value stays between zero and one hundred, this table has at least a thousand rows. Checks run inside pipelines and stop bad data before it reaches reports.

In 2026 Fivetran became steward of the open-source GX Core project, while FICO acquired the commercial GX Cloud product, so check the current governance before committing. It can be heavy to configure, and teams sometimes prefer simpler checks in dbt tests or tools like Soda and Pandera. For regulated or critical data, its structured validation and documentation are valuable.
