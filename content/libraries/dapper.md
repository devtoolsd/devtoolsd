---
name: Dapper
slug: dapper
rank: 60
language: csharp
description: Simple object mapper for .NET, often called a micro-ORM, that adds fast query and result mapping extension methods to ADO.NET connections.
logo: https://github.com/DapperLib.png?size=96
website: https://github.com/DapperLib/Dapper
github: DapperLib/Dapper
year: 2011
pricing: free
open_source: true
license: Apache-2.0
library_type: database
tags: [orm, micro-orm, sql, dotnet, performance]
frameworks: [aspnet-core, entity-framework-core]
related_libraries: [newtonsoft-json]
---

Dapper was created at Stack Overflow to run SQL quickly. You write queries and call `connection.Query<User>(sql)`, and it maps the results to objects with little overhead.

Many teams use it alongside Entity Framework for performance-critical reads. You write the SQL yourself, which means more control and more responsibility.
