---
name: PostgREST
slug: postgrest
rank: 54
website: https://docs.postgrest.org
description: Standalone web server that turns a PostgreSQL schema directly into a RESTful API, using database roles and row-level security for access control.
tool_type: api
pricing: free
open_source: true
license: MIT
github: PostgREST/postgrest
logo: https://github.com/PostgREST.png?size=96
docs_url: https://docs.postgrest.org
categories: [api-tools, databases]
tags: [postgresql, rest, api, haskell, row-level-security]
platforms: [linux, macos, windows]
languages: [haskell]
language: haskell
features:
  - Tables and views become REST endpoints
  - Filtering, ordering, and embedding of related rows
  - Authentication through JWTs mapped to database roles
  - Single small binary
install: |
  brew install postgrest
---

PostgREST's idea is that the database is already your API and permission system. Define tables, views, and row-level security, and it exposes them over HTTP with filters in the query string. Supabase's API layer is built on it.

You must design your schema and policies carefully, since they are your security boundary. It is superb for internal tools and prototypes, but complex business logic usually still belongs in application code or database functions.
