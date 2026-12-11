---
name: Entity Framework Core
slug: entity-framework-core
rank: 74
language: csharp
description: Microsoft's object-relational mapper for .NET, with LINQ queries, migrations, and support for many databases.
logo: https://github.com/dotnet.png?size=96
website: https://learn.microsoft.com/ef/core
github: dotnet/efcore
year: 2016
pricing: free
open_source: true
license: MIT
tool_type: data
tags: [orm, dotnet, csharp, linq, migrations]
related_frameworks: [aspnet-core, blazor, hibernate]
features:
  - "LINQ queries translated to SQL"
  - "Code-first migrations"
  - "Change tracking and relationships"
  - "Providers for SQL Server, PostgreSQL, SQLite, and Cosmos DB"
install:
  dotnet: "dotnet add package Microsoft.EntityFrameworkCore.SqlServer"
---

Entity Framework Core is the default way .NET applications talk to relational databases. You define classes, write LINQ queries in C#, and EF turns them into SQL, tracks changes, and saves them back. Migrations generate schema changes from your model.

It integrates tightly with ASP.NET Core through dependency injection, and providers exist for SQL Server, PostgreSQL, SQLite, MySQL, and Cosmos DB.

Like all ORMs, it can generate inefficient queries if you are not careful, so inspect the SQL it produces and watch for N+1 patterns. Micro-ORMs such as Dapper are popular where performance and control matter most, and some teams use both together.
