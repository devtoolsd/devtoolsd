---
name: Maven Central
slug: maven-central
rank: 66
website: https://central.sonatype.com
description: The main repository for Java and JVM libraries, used by Maven, Gradle, and sbt, operated by Sonatype.
tool_type: platform
pricing: free
open_source: false
docs_url: https://central.sonatype.org
categories: [package-managers]
tags: [java, jvm, registry, artifacts, sonatype]
platforms: [web]
company: Sonatype
features:
  - Standard coordinates of group, artifact, and version
  - Signed releases with checksums
  - Searchable portal for artifacts
  - Publishing through the Central Portal
---

Maven Central stores nearly every Java library you depend on. Artifacts are immutable, signed, and named by group, artifact, and version, which makes builds repeatable across tools.

Publishing requires verifying namespace ownership and signing artifacts, which has a learning curve. Sonatype moved to a new Central Portal for publishing in recent years. Most developers only consume it, through Gradle or Maven.
