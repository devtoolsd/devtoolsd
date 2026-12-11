---
name: Akka
slug: akka
rank: 40
language: scala
description: Actor-model toolkit for building concurrent, distributed, resilient applications on the JVM, now under the Business Source License.
logo: https://github.com/akka.png?size=96
website: https://akka.io
github: akka/akka-core
year: 2009
pricing: freemium
open_source: false
license: BSL-1.1
tool_type: other
tags: [actors, concurrency, scala, jvm, distributed, reactive]
related_frameworks: [play, spring-boot]
features:
  - "Actors that process messages and encapsulate state"
  - "Akka Streams for backpressured data pipelines"
  - "Clustering, sharding, and persistence"
  - "Java and Scala APIs"
install:
  sbt: "libraryDependencies += \"com.typesafe.akka\" %% \"akka-actor-typed\" % \"<version>\""
---

Akka popularized the actor model on the JVM, in which independent actors hold their own state and communicate by sending messages. That approach makes concurrency easier to reason about and scales from one machine to a cluster, with tools for supervision, sharding, and event sourcing. Play Framework was built on it.

In 2022 Lightbend moved Akka from Apache-2.0 to the Business Source License, which requires a commercial license for larger companies. The community responded with Apache Pekko, a fork of the last open version, which many users migrated to.

For new projects, consider whether you need actors at all, since virtual threads and structured concurrency in modern Java handle many cases. If you do, compare Akka's licensing with Pekko before committing.
