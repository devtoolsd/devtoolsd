---
name: kotlinx.serialization
slug: kotlinx-serialization
rank: 62
language: kotlin
description: Kotlin's official multiplatform serialization library that converts objects to JSON, Protobuf, CBOR, and more using a compiler plugin.
logo: https://github.com/Kotlin.png?size=96
website: https://github.com/Kotlin/kotlinx.serialization
github: Kotlin/kotlinx.serialization
year: 2018
pricing: free
open_source: true
license: Apache-2.0
library_type: serialization
tags: [json, serialization, kotlin, multiplatform, protobuf]
frameworks: [ktor, spring-boot]
related_libraries: [jackson, kotlinx-coroutines]
---

Annotate a class with `@Serializable` and the compiler plugin generates serializers with no reflection, which works on every Kotlin platform. Ktor uses it by default.

It is stricter than Jackson about unknown and missing fields unless you configure leniency. It is the natural choice for Kotlin Multiplatform projects.
