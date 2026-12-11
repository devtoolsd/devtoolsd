---
name: Metabase
slug: metabase
rank: 68
website: https://www.metabase.com
description: Open-source business intelligence tool that lets anyone ask questions of company data through a friendly query builder and dashboards.
tool_type: platform
pricing: freemium
open_source: true
license: AGPL-3.0
github: metabase/metabase
logo: https://github.com/metabase.png?size=96
docs_url: https://www.metabase.com/docs
categories: [data-engineering, analytics]

tags: [bi, dashboards, sql, analytics, self-hosted]
platforms: [web, linux]
languages: [clojure]
language: clojure
features:
  - Point-and-click query builder and a full SQL editor
  - Dashboards, alerts, and scheduled emails
  - Connects to Postgres, MySQL, BigQuery, Snowflake, and more
  - Embedding for customer-facing analytics
install: |
  docker run -d -p 3000:3000 --name metabase metabase/metabase
---

Metabase is what many small companies use to give non-engineers access to data. Connect it to your database, and anyone can build charts by clicking, while analysts drop into SQL when they need to. Dashboards, scheduled reports, and alerts follow naturally.

You can self-host the open-source edition with one Docker command, or use the hosted service. Embedding options let you show analytics inside your own product.

Governance matters as usage grows, and a semantic layer such as dbt models helps keep metrics consistent. The AGPL license is important if you embed it commercially. For heavier enterprise needs, Superset, Looker, or Power BI may be a better fit.
