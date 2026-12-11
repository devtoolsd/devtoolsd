---
name: MotherDuck
slug: motherduck
rank: 38
website: https://motherduck.com
description: Managed cloud service for DuckDB that combines local and cloud execution, with sharing and collaboration for analytical databases.
tool_type: database
pricing: freemium
open_source: false
docs_url: https://motherduck.com/docs
categories: [databases, data-engineering]
tags: [duckdb, analytics, serverless, cloud, olap]
platforms: [web]
company: MotherDuck
features:
  - Run DuckDB queries in the cloud from your laptop
  - Hybrid execution splits work between local and cloud
  - Shared databases and a web notebook
  - Works with dbt and common BI tools
---

MotherDuck takes the DuckDB engine you can already run locally and adds a persistent cloud home for data. Queries can join local files with cloud tables, and teammates can share databases without moving data around.

It targets small and mid-sized analytics where a giant warehouse is overkill. It depends on DuckDB's single-node design, so very large workloads belong on systems built for distributed execution.
