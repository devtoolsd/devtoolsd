---
name: TypeORM
slug: typeorm
rank: 58
language: typescript
description: ORM for TypeScript and JavaScript that uses decorators to map classes to tables, supporting Active Record and Data Mapper patterns.
logo: https://github.com/typeorm.png?size=96
website: https://typeorm.io
github: typeorm/typeorm
year: 2016
pricing: free
open_source: true
license: MIT
tool_type: data
tags: [orm, typescript, decorators, sql, nestjs]
related_frameworks: [prisma, drizzle-orm, nestjs]
features:
  - "Entities defined with decorators"
  - "Migrations, relations, and query builder"
  - "Supports Postgres, MySQL, SQLite, SQL Server, and more"
  - "Integrated with NestJS"
install:
  npm: "npm install typeorm reflect-metadata"
---

TypeORM brought the style of Hibernate and Entity Framework to TypeScript. You annotate classes as entities, define relations with decorators, and use repositories or a query builder to read and write. It supports both Active Record and Data Mapper patterns.

It is the default ORM in many NestJS tutorials and a large amount of existing code relies on it.

The project's maintenance has been uneven for stretches, and its TypeScript types are looser than newer ORMs. Prisma and Drizzle provide stronger type safety and, for many teams, a better experience. It is a reasonable pick when you want decorators and a familiar enterprise-style model.
