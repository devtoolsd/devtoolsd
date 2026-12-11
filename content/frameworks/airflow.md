---
name: Apache Airflow
slug: airflow
rank: 80
language: python
description: Platform for authoring, scheduling, and monitoring data pipelines as Python code, widely used for batch workflows.
logo: https://github.com/apache.png?size=96
website: https://airflow.apache.org
github: apache/airflow
year: 2015
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [orchestration, workflows, data-engineering, python, scheduling]
related_frameworks: [dagster, prefect, dbt, apache-spark]
features:
  - "DAGs defined in Python"
  - "Scheduler, web UI, and rich logging"
  - "Hundreds of provider packages for clouds and databases"
  - "Retries, backfills, and SLAs"
install:
  pip: "pip install apache-airflow"
---

Airflow is the workflow scheduler most data teams have used at some point. You write a DAG in Python, a graph of tasks with dependencies, and the scheduler runs it on a cadence with retries and alerting. The web UI shows run history, logs, and what failed.

Its provider ecosystem covers nearly every cloud service and database, and managed offerings from AWS, Google, and Astronomer remove most of the operational pain. Airflow 3 modernized the architecture and added features such as better support for event-driven runs.

Critics point out that it is heavy for small jobs and awkward for dynamic workflows. Dagster and Prefect offer fresher designs. Airflow's advantage is that it is everywhere, and knowing it is useful for any data engineering role.
