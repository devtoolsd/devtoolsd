---
name: Insomnia
slug: insomnia
rank: 58
website: https://insomnia.rest
description: Open-source API client from Kong for REST, GraphQL, gRPC, and WebSocket requests, with optional cloud sync.
tool_type: api
pricing: freemium
open_source: true
license: Apache-2.0
github: Kong/insomnia
logo: https://github.com/Kong.png?size=96
docs_url: https://docs.insomnia.rest
categories: [api-tools]

tags: [api, rest, graphql, grpc, kong]
platforms: [windows, macos, linux]
company: Kong
languages: [typescript]
language: typescript
features:
  - Clean interface for REST, GraphQL, and gRPC
  - Environment variables and request chaining
  - Git sync and local scratch pad
  - OpenAPI import and design tools
install: |
  brew install --cask insomnia
---

Insomnia has long been the neat, focused alternative to Postman. It handles REST, GraphQL, gRPC, and WebSockets, lets you chain values from one response into the next request, and imports OpenAPI specs to give you a ready collection.

In 2023 a release that forced cloud accounts angered many users, and the project walked some of that back by restoring local options. It is open source under Apache-2.0, owned by Kong, and offers Git sync for teams.

Bruno has since taken much of the "local and file-based" audience, so the choice depends on whether you want a mature graphical client with optional sync or plain text collections. Check which storage mode your team needs before adopting it.
