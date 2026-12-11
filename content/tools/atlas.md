---
name: Atlas
slug: atlas
rank: 36
website: https://atlasgo.io
description: Schema management tool that declares your desired database state as code and plans migrations automatically, with linting and CI checks.
tool_type: database
pricing: freemium
open_source: true
license: Apache-2.0
github: ariga/atlas
logo: https://github.com/ariga.png?size=96
docs_url: https://atlasgo.io/docs
categories: [database-tools]
tags: [migrations, schema-as-code, declarative, go, ci]
platforms: [macos, linux, windows]
company: Ariga
languages: [go]
language: go
features:
  - Declarative schema in HCL, SQL, or ORM models
  - Plans migrations by diffing against a live database
  - Migration linting for destructive changes
  - Integrations with GORM, Ent, SQLAlchemy, and Drizzle
install: |
  curl -sSf https://atlasgo.sh | sh
---

Atlas offers a Terraform-like approach to schemas. You describe the tables you want, and it works out the changes to get there, warning you about risky operations such as dropping a column that has data.

It can read ORM models from several ecosystems and fits into CI as a gate. Some advanced features are in the commercial version, and teams that prefer hand-written SQL migrations may find declarative planning less transparent.
