---
name: Convex
slug: convex
rank: 54
website: https://www.convex.dev
description: Reactive backend platform where you write database queries and server functions in TypeScript, with live updates in the client.
tool_type: cloud
pricing: freemium
open_source: true
license: FSL-1.1-Apache-2.0
github: convex/convex-backend
logo: https://github.com/convex.png?size=96
docs_url: https://docs.convex.dev
categories: [backend-as-a-service, databases]

tags: [baas, typescript, realtime, reactive, database]
platforms: [web]
languages: [typescript, rust]
language: typescript
features:
  - TypeScript functions for queries, mutations, and actions
  - Transactional database with automatic reactivity
  - Auth, file storage, scheduling, and vector search
  - Backend source is available for self-hosting
install: |
  npm install convex
---

Convex combines a database and a server runtime so that your application state stays in sync automatically. You write queries as TypeScript functions, and every client that depends on one receives updates when the data changes, with no manual subscriptions or cache invalidation. Transactions are serializable by default.

It includes authentication integrations, file storage, scheduled functions, and vector search, and its type-safe API from database to React component is a pleasure for TypeScript developers.

The backend source has been published under the Functional Source License, which converts to Apache-2.0 later, so self-hosting is possible with some caveats. Its own data model and query language mean you are tied to it more than with plain Postgres. It suits real-time collaborative apps well.
