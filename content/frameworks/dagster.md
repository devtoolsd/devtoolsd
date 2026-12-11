---
name: Dagster
slug: dagster
rank: 52
language: python
description: Data orchestrator organized around assets rather than tasks, with built-in lineage, testing, and a modern web UI.
logo: https://github.com/dagster-io.png?size=96
website: https://dagster.io
github: dagster-io/dagster
year: 2019
pricing: freemium
open_source: true
license: Apache-2.0
tool_type: data
tags: [orchestration, data-engineering, python, assets, lineage]
related_frameworks: [airflow, prefect, dbt]
features:
  - "Software-defined assets describe the data you want to exist"
  - "Lineage and freshness tracking"
  - "First-class dbt integration"
  - "Local development and testing support"
install:
  pip: "pip install dagster dagster-webserver"
---

Dagster thinks in terms of data assets, such as a table or a model file, rather than the tasks that produce them. You declare an asset and its dependencies, and the orchestrator builds a graph showing what exists, how fresh it is, and what depends on it. That framing matches how analysts talk about their work.

It has first-class testing, a good local development loop, and tight dbt integration, which has won it fans among analytics engineers who found Airflow clunky.

Airflow has a far larger installed base and more provider packages, so Dagster can mean writing a few integrations yourself. Teams starting fresh and valuing developer experience often choose it, while those inheriting a large Airflow estate usually stay.
