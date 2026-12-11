---
name: GraphQL
slug: graphql
rank: 72
website: https://graphql.org
description: Query language and runtime for APIs that lets clients request exactly the fields they need from a single endpoint.
tool_type: api
pricing: free
open_source: true
license: MIT
github: graphql/graphql-spec
logo: https://github.com/graphql.png?size=96
docs_url: https://graphql.org/learn
categories: [api-tools]

tags: [graphql, api, query-language, schema, facebook]
platforms: [web]
company: GraphQL Foundation
features:
  - Strongly typed schema as the contract
  - Clients specify the exact data shape they want
  - Queries, mutations, and subscriptions
  - Introspection powers tools like GraphiQL
---

GraphQL began at Facebook to fix over-fetching and under-fetching in mobile apps. A client sends a query describing the fields it needs, possibly across related objects, and the server returns exactly that in one round trip. The schema is a typed contract, which makes tooling such as autocomplete and code generation possible.

It shines for apps with varied clients and deeply connected data, and for composing many backends behind one graph. Servers like Apollo, Hasura, and GraphQL Yoga implement it.

It adds complexity. Caching is harder than with REST, naive resolvers cause N+1 query problems, and exposing a flexible query language invites expensive requests unless you add limits. Many teams find REST plus OpenAPI simpler. Pick GraphQL when the flexibility is worth the operational cost.
