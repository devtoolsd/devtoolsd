---
name: Payload
slug: payload
rank: 66
website: https://payloadcms.com
description: Code-first, TypeScript headless CMS and application framework that installs directly inside a Next.js project.
tool_type: platform
pricing: freemium
open_source: true
license: MIT
github: payloadcms/payload
logo: https://github.com/payloadcms.png?size=96
docs_url: https://payloadcms.com/docs
categories: [cms]

tags: [headless-cms, typescript, nextjs, self-hosted, admin-panel]
platforms: [web, linux, macos, windows]
languages: [typescript]
language: typescript
features:
  - Config defined in TypeScript, with generated types
  - Admin panel and APIs inside your Next.js app
  - Access control written as functions
  - Works with Postgres, SQLite, and MongoDB
  - Authentication, drafts, and live preview
install: |
  npx create-payload-app@latest
---

Payload flips the usual CMS model. Instead of a separate server, it runs inside your Next.js application, and you describe collections, fields, and access rules in TypeScript. You get an admin panel, REST and GraphQL APIs, and typed data access without leaving your codebase.

Access control is plain functions, so permissions can express real business rules, and hooks let you run code on every operation. It supports Postgres, SQLite, and MongoDB.

It suits developers who want a CMS that behaves like part of their app. Non-technical teams may find editor setup takes effort, and since it lives in your project, you own deployment and upgrades. For TypeScript-heavy projects, it is one of the most pleasant options available.
