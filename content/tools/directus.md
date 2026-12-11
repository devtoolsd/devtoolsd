---
name: Directus
slug: directus
rank: 50
website: https://directus.com
description: Open data platform that wraps any SQL database with an instant REST and GraphQL API and a no-code admin app.
tool_type: platform
pricing: freemium
open_source: true
license: BUSL-1.1
github: directus/directus
logo: https://github.com/directus.png?size=96
docs_url: https://docs.directus.io
categories: [cms, backend-as-a-service]
tags: [headless-cms, sql, api, admin, node]
platforms: [web, linux]
languages: [typescript]
language: typescript
features:
  - Connects to an existing SQL database
  - Admin app for editing data and managing users
  - Granular roles and permissions
  - Flows for automation and webhooks
install: |
  npx directus-template-cli@latest init
---

Directus sits on top of a database you own and adds an API and a polished editing interface. Because it introspects your schema, it works on existing databases as well as new ones, which separates it from CMSs that impose their own tables.

The Business Source License allows free use for smaller organizations and requires a license for large companies, so read the terms. It overlaps with Strapi and Payload, and its strength is data-first projects with SQL at the center.
