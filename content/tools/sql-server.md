---
name: Microsoft SQL Server
slug: sql-server
rank: 66
website: https://www.microsoft.com/sql-server
description: Microsoft's relational database with T-SQL, deep Windows and .NET integration, and editions that now run on Linux and in containers.
tool_type: database
pricing: freemium
open_source: false
docs_url: https://learn.microsoft.com/sql/sql-server
categories: [databases]

tags: [sql, relational, microsoft, tsql, enterprise]
platforms: [windows, linux]
company: Microsoft
features:
  - T-SQL, stored procedures, and strong tooling in SSMS and Azure Data Studio
  - Always On availability groups and columnstore indexes
  - Free Developer and Express editions
  - Runs on Linux and in Docker
install: |
  docker run -e "ACCEPT_EULA=Y" -e "MSSQL_SA_PASSWORD=<password>" -p 1433:1433 mcr.microsoft.com/mssql/server:2022-latest
---

SQL Server is the standard database in many enterprises, particularly those built around .NET, Windows, and Microsoft tools. It offers a mature query optimizer, strong tooling, integrated reporting and analytics options, and tight integration with Entity Framework and Azure.

Since 2017 it has run on Linux and in containers, which makes it easy to try. The Developer edition is free for non-production use and Express is free with size limits, while production editions carry licensing costs that can be significant.

Outside Microsoft-centric organizations it is less common, with PostgreSQL taking more new projects. If your company runs on it, you will benefit from learning execution plans, indexing strategies, and the specific behavior of T-SQL.
