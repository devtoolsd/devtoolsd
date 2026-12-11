---
name: tRPC
slug: trpc
rank: 76
language: typescript
description: Build end-to-end typesafe APIs in TypeScript with no schemas or code generation, sharing types between server and client.
logo: https://github.com/trpc.png?size=96
website: https://trpc.io
github: trpc/trpc
year: 2021
pricing: free
open_source: true
license: MIT
library_type: http
tags: [api, typescript, rpc, type-safe, nextjs]
frameworks: [nextjs, react, nestjs, fastify]
related_libraries: [zod, tanstack-query]
---

tRPC lets a TypeScript client call server functions as if they were local, and the compiler knows the input and output types. You define procedures with Zod input validation on the server, import the router type on the client, and get autocomplete and errors across the boundary, with no OpenAPI file or generated client.

It integrates with TanStack Query on the React side and runs on Next.js, Express, Fastify, and edge runtimes.

It works best when the front end and back end live in one TypeScript monorepo. Public APIs for third parties and non-TypeScript clients need REST or GraphQL instead. For full-stack TypeScript apps, it removes a surprising amount of friction.
