---
name: Airbyte
slug: airbyte
rank: 52
website: https://airbyte.com
description: Data integration platform with hundreds of connectors for moving data from APIs and databases into warehouses and lakes.
tool_type: platform
pricing: freemium
open_source: false
license: Elastic-2.0
github: airbytehq/airbyte
logo: https://github.com/airbytehq.png?size=96
docs_url: https://docs.airbyte.com
categories: [data-engineering]

tags: [etl, elt, connectors, data-pipelines, integration]
platforms: [web, linux]
company: Airbyte
languages: [java, python]
language: java
features:
  - Large catalog of source and destination connectors
  - Connector builder for custom APIs
  - Incremental syncs and change data capture
  - Self-hosted or Airbyte Cloud
install: |
  abctl local install
---

Airbyte handles the unglamorous work of copying data from systems like Stripe, Salesforce, Postgres, and Google Analytics into a warehouse such as BigQuery or Snowflake. Each connector knows how to authenticate, page through an API, and track what has already been synced, so you configure instead of coding.

It supports incremental syncs and change data capture for databases, and a connector builder lets you create new ones quickly. You can self-host it or use the cloud service.

Connector quality varies, especially for community-maintained ones, so test the sources you depend on. The core is under the Elastic License 2.0, which is source-available but not open source in the strict sense. Fivetran is the main commercial alternative.
