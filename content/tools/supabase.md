---
name: Supabase
slug: supabase
rank: 90
website: https://supabase.com
description: Open-source Firebase alternative built on Postgres, with auth, storage, realtime, edge functions, and vector search.
tool_type: cloud
pricing: freemium
open_source: true
license: Apache-2.0
github: supabase/supabase
logo: https://github.com/supabase.png?size=96
docs_url: https://supabase.com/docs
categories: [backend-as-a-service, databases]

tags: [postgres, auth, realtime, storage, baas, open-source]
platforms: [web]
languages: [typescript]
language: typescript
features:
  - Full Postgres database with row-level security
  - Auth with email, OAuth, and magic links
  - Storage, realtime subscriptions, and edge functions
  - pgvector for embeddings
  - Self-hostable or hosted
install: |
  npm install @supabase/supabase-js
---

Supabase wraps Postgres in the services most apps need: authentication, file storage, realtime updates, auto-generated REST and GraphQL APIs, and edge functions. Unlike many backends-as-a-service, the core is a regular Postgres database that you can query directly, export, and leave with.

Row-level security policies let the browser talk to the database safely, which makes it a favorite for apps built with React, Next.js, or Flutter. Vector search through pgvector has made it popular for AI features, and tools like Lovable generate projects that use it.

Security policies are easy to misconfigure, so review them before launch. You can self-host the stack, though it involves many components. For a quick, relational backend with an open-source escape hatch, it is one of the best options.
