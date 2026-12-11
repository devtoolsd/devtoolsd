---
name: Polly
slug: polly
rank: 58
language: csharp
description: .NET resilience and transient-fault-handling library with retries, circuit breakers, timeouts, and rate limiting.
logo: https://github.com/App-vNext.png?size=96
website: https://www.pollydocs.org
github: App-vNext/Polly
year: 2013
pricing: free
open_source: true
license: BSD-3-Clause
library_type: async
tags: [resilience, retry, circuit-breaker, dotnet, timeout]
frameworks: [aspnet-core]
related_libraries: [serilog]
---

Remote calls fail in many ways, and Polly gives you composable strategies to cope: retry with backoff, open a circuit after repeated failures, set timeouts, limit concurrency, and fall back to a default. Version 8 introduced resilience pipelines that combine several strategies.

ASP.NET Core integrates it through `HttpClientFactory` and Microsoft's resilience extensions, so adding retries to outgoing HTTP calls takes a few lines.

Retries amplify load on a struggling service, so combine them with circuit breakers and jitter. It is the standard library for resilient .NET services.
