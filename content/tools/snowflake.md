---
name: Snowflake
slug: snowflake
rank: 76
website: https://www.snowflake.com
description: Cloud data platform that separates storage from compute, used for data warehousing, sharing, and increasingly AI workloads.
tool_type: database
pricing: paid
open_source: false
docs_url: https://docs.snowflake.com
categories: [databases, data-engineering]
tags: [data-warehouse, cloud, sql, analytics, data-sharing]
platforms: [web]
company: Snowflake
features:
  - Elastic compute warehouses billed by usage
  - Standard SQL with semi-structured data support
  - Data sharing between accounts
  - Snowpark for Python and Cortex AI functions
---

Snowflake popularized the idea of a warehouse where storage is cheap and shared, and you spin up separate compute clusters for each team. Analysts query with SQL, and engineers load data through pipelines or tools like Airbyte and dbt.

Its pricing is based on compute credits, so unmanaged queries can get expensive and cost monitoring becomes part of the job. It competes with BigQuery and Databricks, and also supports open table formats such as Iceberg.
