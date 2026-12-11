---
name: Postman
slug: postman
rank: 80
website: https://www.postman.com
description: API platform for designing, testing, documenting, and sharing APIs, with collections, environments, and team workspaces.
tool_type: api
pricing: freemium
open_source: false
docs_url: https://learn.postman.com
categories: [api-tools]

tags: [api, rest, graphql, testing, collaboration]
platforms: [windows, macos, linux, web]
company: Postman
features:
  - Collections of requests with variables and environments
  - Test scripts, mock servers, and monitors
  - Support for REST, GraphQL, gRPC, and WebSocket
  - Shared workspaces and generated documentation
  - AI assistant for building requests and tests
install: |
  brew install --cask postman
---

Postman is the tool most developers used when they first learned to poke at an API. You build requests in a graphical interface, save them in collections, switch environments with variables, and write small scripts to check responses. Teams share collections in workspaces, and the platform can generate docs and mock servers from them.

Over the years it grew from a Chrome extension into a large cloud-oriented platform, and some changes frustrated users: accounts became effectively required, and offline use was reduced. That opened the door for Bruno, Insomnia, and Hoppscotch.

It is still the most feature-rich option, especially for organizations that want governance, monitoring, and API catalogs. For solo developers who prefer local files in Git, lighter tools are a better fit.
