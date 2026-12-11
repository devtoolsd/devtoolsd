---
name: Retrofit
slug: retrofit
rank: 62
language: java
description: Type-safe HTTP client for Android and the JVM from Square that turns REST APIs into Java or Kotlin interfaces.
logo: https://github.com/square.png?size=96
website: https://square.github.io/retrofit
github: square/retrofit
year: 2013
pricing: free
open_source: true
license: Apache-2.0
library_type: http
tags: [rest, android, http, okhttp, kotlin]
frameworks: [spring-boot]
related_libraries: [okhttp, jackson]
---

You declare an interface with annotations such as `@GET("users/{id}")`, and Retrofit builds an implementation on top of OkHttp. Converters for Moshi, Gson, and kotlinx.serialization handle JSON.

It has been the default approach to networking on Android for years. Kotlin coroutine support makes calls easy to compose.
