---
name: Orleans
slug: orleans
rank: 40
language: csharp
description: Cross-platform .NET framework for distributed applications based on virtual actors called grains, created at Microsoft Research and used for Halo.
logo: https://github.com/dotnet.png?size=96
website: https://learn.microsoft.com/dotnet/orleans
github: dotnet/orleans
year: 2015
pricing: free
open_source: true
license: MIT
tool_type: other
tags: [dotnet, actors, distributed, cloud, scalability]
related_frameworks: [aspnet-core, akka]
features:
  - "Grains with single-threaded state and methods"
  - "Automatic activation and placement across a cluster"
  - "Persistence and timers"
  - "Streams and reminders"
install:
  dotnet: "dotnet add package Microsoft.Orleans.Server"
---

Orleans simplifies building scalable stateful services. A grain is an object with an identity, and the runtime activates it on demand and routes calls to it wherever it lives in the cluster.

It powers online services such as Halo's backend and many enterprise systems. The programming model is specific, so evaluate whether virtual actors match your workload.
