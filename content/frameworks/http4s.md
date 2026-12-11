---
name: http4s
slug: http4s
rank: 34
language: scala
description: Typeful, functional Scala library for HTTP servers and clients, built on Cats Effect and fs2 streams.
logo: https://github.com/http4s.png?size=96
website: https://http4s.org
github: http4s/http4s
year: 2013
pricing: free
open_source: true
license: Apache-2.0
tool_type: web
tags: [scala, http, functional, cats-effect, streaming]
related_frameworks: [play, zio, cats-effect]
features:
  - "Routes as pure functions"
  - "Streaming request and response bodies"
  - "Multiple server backends"
  - "Middleware and typeclass-based composition"
install:
  sbt: "libraryDependencies += \"org.http4s\" %% \"http4s-ember-server\" % \"<version>\""
---

http4s treats an HTTP service as a function from request to response, wrapped in an effect type. That makes services easy to test and compose, and it appeals to teams invested in functional Scala.

The learning curve includes Cats Effect and fs2. For a conventional approach, Play is more approachable.
