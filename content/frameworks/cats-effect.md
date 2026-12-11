---
name: Cats Effect
slug: cats-effect
rank: 38
language: scala
description: Pure functional runtime and effect library for Scala, providing IO, fibers, and resource safety, and the base of the Typelevel stack.
logo: https://github.com/typelevel.png?size=96
website: https://typelevel.org/cats-effect
github: typelevel/cats-effect
year: 2017
pricing: free
open_source: true
license: Apache-2.0
tool_type: other
tags: [scala, effects, concurrency, typelevel, functional]
related_frameworks: [http4s, zio]
features:
  - "IO type for describing side effects"
  - "Fibers, queues, and semaphores"
  - "Resource management guarantees"
  - "Foundation for http4s, fs2, and Doobie"
install:
  sbt: "libraryDependencies += \"org.typelevel\" %% \"cats-effect\" % \"<version>\""
---

Cats Effect gives Scala developers a principled foundation for concurrent programs, with cancelation and resource safety built in. Libraries like http4s, fs2, and Doobie sit on top of it.

It is aimed at teams comfortable with functional programming concepts. The ecosystem is cohesive but demands patience from newcomers.
