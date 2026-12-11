---
name: Apache Superset
slug: apache-superset
rank: 58
website: https://superset.apache.org
description: Open-source data exploration and visualization platform with a rich chart library and a SQL lab, originally built at Airbnb.
tool_type: platform
pricing: free
open_source: true
license: Apache-2.0
github: apache/superset
logo: https://github.com/apache.png?size=96
docs_url: https://superset.apache.org/docs
categories: [data-engineering, analytics]

tags: [bi, dashboards, visualization, sql, python]
platforms: [web, linux]
languages: [python, typescript]
language: python
features:
  - Wide range of chart types and dashboards
  - SQL Lab for ad-hoc queries
  - Connects to most SQL databases through SQLAlchemy
  - Role-based access and caching
install: |
  docker compose -f docker-compose-non-dev.yml up
---

Superset began at Airbnb and joined the Apache Software Foundation. It offers dozens of chart types, a dashboard builder, and SQL Lab for writing queries, and it connects to anything SQLAlchemy supports, which covers most databases and warehouses.

It is fully open source and highly configurable, which is why companies choose it as a free alternative to Tableau or Looker.

That flexibility comes with setup effort. A production deployment needs a metadata database, a cache, and workers, and the interface is more technical than Metabase's. Hosted versions such as Preset take away the operations work. It suits data teams who are comfortable with SQL and want full control.
