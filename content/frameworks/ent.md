---
name: Ent
slug: ent
rank: 48
language: go
description: Entity framework for Go that models schemas as code, generates a typed API, and supports graph traversal and several databases.
logo: https://github.com/ent.png?size=96
website: https://entgo.io
github: ent/ent
year: 2019
pricing: free
open_source: true
license: Apache-2.0
tool_type: data
tags: [go, orm, codegen, graph, sql]
related_frameworks: [gorm, gin]
features:
  - "Schema defined in Go code"
  - "Generated type-safe queries"
  - "Graph traversal across relations"
  - "GraphQL and gRPC extensions"
install:
  go: "go get entgo.io/ent/cmd/ent"
---

Ent starts from a schema in Go and generates a strongly typed client for creating, querying, and traversing entities. Because it generates code, mistakes show up at compile time, not at runtime.

It came from Facebook and is now maintained with Ariga's Atlas for migrations. It is more structured than GORM, with a heavier setup.
