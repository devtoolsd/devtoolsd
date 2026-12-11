---
name: Drizzle ORM
slug: drizzle-orm
rank: 78
language: typescript
description: Lightweight TypeScript ORM that stays close to SQL, with schema-as-code, typed queries, and a migration tool called Drizzle Kit.
logo: https://github.com/drizzle-team.png?size=96
website: https://orm.drizzle.team
github: drizzle-team/drizzle-orm
year: 2022
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [orm, typescript, sql, postgres, sqlite, migrations]
related_frameworks: [prisma, sqlalchemy]
features:
  - "Schema defined in TypeScript, types inferred"
  - "SQL-like query builder plus a relational query API"
  - "Drizzle Kit generates and runs migrations"
  - "Works with Postgres, MySQL, SQLite, and serverless drivers"
install:
  npm: "npm install drizzle-orm && npm install -D drizzle-kit"
---

Drizzle describes itself as "if you know SQL, you know Drizzle." You define tables in TypeScript, and queries look like SQL with types: `db.select().from(users).where(eq(users.id, 1))`. The result types are inferred, so there is no separate code generation step.

It is small, has no heavy runtime, and works in serverless and edge environments, which suits Cloudflare Workers and Vercel. Drizzle Kit produces SQL migrations from your schema changes.

Prisma offers a more abstracted experience with a bigger toolkit, and some teams prefer that. Drizzle's appeal is closeness to SQL, performance, and small footprint. It has grown quickly into a top choice for new TypeScript backends.
