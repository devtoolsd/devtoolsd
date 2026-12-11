---
name: Hasura
slug: hasura
rank: 54
website: https://hasura.io
description: Platform that generates instant GraphQL and REST APIs from your databases, with permissions, subscriptions, and remote schema stitching.
tool_type: api
pricing: freemium
open_source: true
license: Apache-2.0
github: hasura/graphql-engine
logo: https://github.com/hasura.png?size=96
docs_url: https://hasura.io/docs
categories: [api-tools, databases]
tags: [graphql, api, postgres, realtime, permissions]
platforms: [web, linux]
company: Hasura
languages: [haskell]
language: haskell
features:
  - GraphQL API from your Postgres schema
  - Role-based permissions down to the row
  - Live queries over subscriptions
  - Event triggers and actions for custom logic
install: |
  docker run -p 8080:8080 hasura/graphql-engine
---

Hasura points at a database and gives you a GraphQL API with filtering, pagination, joins, and real-time subscriptions. Row-level permissions are configured in a console, which shortens the time to build a data-heavy app.

The classic version is open source under Apache-2.0, while the newer Data Delivery Network is a separate commercial product, so check which one you are adopting. Supabase and PostgREST give similar ideas through REST.
