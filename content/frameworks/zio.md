---
name: ZIO
slug: zio
rank: 38
language: scala
description: Library for asynchronous and concurrent programming in Scala, built around a powerful effect type with typed errors and a rich ecosystem.
logo: https://github.com/zio.png?size=96
website: https://zio.dev
github: zio/zio
year: 2017
pricing: free
open_source: true
license: Apache-2.0
tool_type: other
tags: [scala, effects, concurrency, functional, fibers]
related_frameworks: [cats-effect, http4s, akka]
features:
  - "ZIO effect with environment, error, and result types"
  - "Lightweight fibers and structured concurrency"
  - "Streams, STM, and testing tools"
  - "Libraries for HTTP, JSON, and databases"
install:
  sbt: "libraryDependencies += \"dev.zio\" %% \"zio\" % \"<version>\""
---

ZIO describes programs as values that can fail with typed errors and need certain services, which the compiler tracks. This leads to code that is testable and handles concurrency safely.

It competes with Cats Effect in Scala's functional world, with a more batteries-included feel. Learning it takes time, and Java's virtual threads reduce some of the original motivation for effect systems on the JVM.
