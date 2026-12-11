---
name: Appsmith
slug: appsmith
rank: 44
website: https://www.appsmith.com
description: Open-source low-code platform for building internal tools, with drag-and-drop widgets, database connectors, and custom JavaScript.
tool_type: platform
pricing: freemium
open_source: true
license: Apache-2.0
github: appsmithorg/appsmith
logo: https://github.com/appsmithorg.png?size=96
docs_url: https://docs.appsmith.com
categories: [workflow-automation, ai-app-builders]
tags: [low-code, internal-tools, dashboards, self-hosted, javascript]
platforms: [web, linux]
company: Appsmith
languages: [typescript, java]
language: typescript
features:
  - Drag-and-drop UI with a large widget set
  - Connects to databases, REST, and GraphQL APIs
  - JavaScript anywhere you need logic
  - Self-hosted community edition
install: |
  docker run -d -p 80:80 appsmith/appsmith-ce
---

Appsmith helps teams build admin panels and dashboards without starting a web project. You connect a database, drop in tables and forms, and write JavaScript for custom behavior. It is the open-source counterpart to Retool.

It is best for internal tools where speed matters more than polish. Limit what each app can do with database credentials, since a convenient admin interface is also a powerful one.
