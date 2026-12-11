---
name: Serilog
slug: serilog
rank: 62
language: csharp
description: Structured logging library for .NET that captures properties, not just text, with a large collection of sinks.
logo: https://github.com/serilog.png?size=96
website: https://serilog.net
github: serilog/serilog
year: 2013
pricing: free
open_source: true
license: Apache-2.0
library_type: logging
tags: [logging, dotnet, structured, sinks, csharp]
frameworks: [aspnet-core]
related_libraries: [newtonsoft-json]
---

Serilog treats log events as structured data. A message template like `Processed {OrderId} in {Elapsed} ms` keeps `OrderId` and `Elapsed` as properties, which can be sent to Seq, Elasticsearch, Application Insights, or files and then queried.

Sinks and enrichers add destinations and context, and integration with ASP.NET Core is a one-liner. It plugs into `Microsoft.Extensions.Logging`, so libraries that use the standard abstraction log through it.

Configuration through JSON files makes environment-specific settings simple. It is the most popular third-party logging library in .NET, and a sensible default for structured logs.
