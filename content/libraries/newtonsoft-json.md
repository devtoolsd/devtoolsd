---
name: Newtonsoft.Json
slug: newtonsoft-json
rank: 70
language: csharp
description: Long-time standard JSON framework for .NET, with flexible serialization, LINQ to JSON, and schema features.
website: https://www.newtonsoft.com/json
github: JamesNK/Newtonsoft.Json
year: 2006
pricing: free
open_source: true
license: MIT
library_type: serialization
tags: [json, dotnet, csharp, serialization, linq]
frameworks: [aspnet-core]
related_libraries: [jackson, serde]
---

Json.NET, as many still call it, was the way to handle JSON in .NET for years. It serializes objects with attributes and converters, parses documents into a LINQ-queryable tree, and handles awkward shapes that stricter serializers reject.

It is installed in a huge number of projects, and many third-party libraries depend on it.

Microsoft's `System.Text.Json` is now built into .NET, faster, and the default in ASP.NET Core. New code should prefer it unless you need Newtonsoft's flexibility, such as polymorphism and dynamic handling. Plan a migration rather than mixing both without care.
