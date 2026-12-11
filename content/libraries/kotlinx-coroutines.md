---
name: kotlinx.coroutines
slug: kotlinx-coroutines
rank: 80
language: kotlin
description: JetBrains' library for coroutines in Kotlin, providing structured concurrency, flows, channels, and async primitives.
logo: https://github.com/Kotlin.png?size=96
website: https://kotlinlang.org/docs/coroutines-overview.html
github: Kotlin/kotlinx.coroutines
year: 2017
pricing: free
open_source: true
license: Apache-2.0
library_type: async
tags: [coroutines, kotlin, async, flow, concurrency]
frameworks: [ktor, spring-boot, jetpack-compose]
related_libraries: [okhttp]
---

Coroutines let Kotlin code be written sequentially while suspending instead of blocking, so `val user = api.fetchUser()` can wait for a network call without holding a thread. Structured concurrency ties child jobs to a scope, which means cancelling the parent cancels everything beneath it and leaks are rare.

Flows model streams of values, covering many cases where RxJava was used, and channels support communication between coroutines.

It is the foundation of async code in Android, Ktor, and Spring's Kotlin support. Cancellation and exception propagation rules deserve careful study. Once they click, it is one of the nicest concurrency models around.
