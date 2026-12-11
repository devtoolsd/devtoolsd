---
name: Apache Pekko
slug: pekko
rank: 36
language: scala
description: Apache-licensed fork of Akka 2.6 providing actors, streams, and clustering for the JVM, maintained by the Apache Software Foundation.
logo: https://github.com/apache.png?size=96
website: https://pekko.apache.org
github: apache/pekko
year: 2022
pricing: free
open_source: true
license: Apache-2.0
tool_type: other
tags: [actors, concurrency, jvm, akka-fork, reactive]
related_frameworks: [akka, play]
features:
  - "Typed actors and supervision"
  - "Pekko Streams with backpressure"
  - "Cluster sharding and persistence"
  - "Java and Scala APIs"
install:
  sbt: "libraryDependencies += \"org.apache.pekko\" %% \"pekko-actor-typed\" % \"<version>\""
---

Pekko exists because Lightbend moved Akka to the Business Source License in 2022. Contributors forked the last Apache-licensed line and moved it to the Apache Software Foundation, where it continues with an open license.

Projects that wanted to avoid the license change, including the Play ecosystem, migrated. Compare it with Akka if you need the newest commercial features.
