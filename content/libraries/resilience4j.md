---
name: Resilience4j
slug: resilience4j
rank: 50
language: java
description: Lightweight fault tolerance library for Java providing circuit breakers, retries, rate limiters, bulkheads, and time limiters.
logo: https://github.com/resilience4j.png?size=96
website: https://resilience4j.readme.io
github: resilience4j/resilience4j
year: 2016
pricing: free
open_source: true
license: Apache-2.0
library_type: async
tags: [resilience, circuit-breaker, retry, rate-limiter, java]
frameworks: [spring-boot, micronaut]
related_libraries: [polly]
---

Resilience4j brings the patterns from Release It! to the JVM through decorators you apply to functions. It replaced Netflix's Hystrix, which entered maintenance mode.

Spring Boot starters expose configuration as properties and metrics for Micrometer. Combine retries with circuit breakers and timeouts, and avoid retrying non-idempotent calls.
