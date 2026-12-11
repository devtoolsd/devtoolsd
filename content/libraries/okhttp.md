---
name: OkHttp
slug: okhttp
rank: 72
language: kotlin
description: Efficient HTTP client for the JVM and Android from Square, with connection pooling, HTTP/2, and an interceptor chain.
website: https://github.com/lysine-dev/okhttp
github: lysine-dev/okhttp
year: 2012
pricing: free
open_source: true
license: Apache-2.0
library_type: http
tags: [http, android, jvm, kotlin, http2]
frameworks: [spring-boot, ktor]
related_libraries: [jackson, guava]
---

OkHttp handles the hard parts of HTTP on Android and the JVM: connection pooling, HTTP/2 multiplexing, transparent gzip, and recovery from common network problems. Interceptors let you add authentication headers, logging, and caching in a clean chain.

Retrofit and many SDKs build on it, and it has been the default in Android for over a decade. Version 5 is written in Kotlin.

Java has a built-in `HttpClient` since version 11, which suits simple server-side needs. OkHttp remains the standard on Android and in Kotlin projects. Use its mock web server for testing clients.
