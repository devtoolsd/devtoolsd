---
name: xUnit.net
slug: xunit
rank: 56
language: csharp
description: Modern, community-focused unit testing tool for .NET, created by the original inventor of NUnit v2.
logo: https://github.com/xunit.png?size=96
website: https://xunit.net
github: xunit/xunit
year: 2007
pricing: free
open_source: true
license: Apache-2.0
tool_type: testing
tags: [testing, dotnet, csharp, unit-tests, theories]
related_frameworks: [aspnet-core, blazor]
features:
  - "[Fact] for simple tests and [Theory] for data-driven ones"
  - "New test class instance per test for isolation"
  - "Parallel test collections by default"
  - "Default choice in many .NET templates"
install:
  dotnet: "dotnet new xunit"
---

xUnit.net is the testing framework most modern .NET projects use. Tests are methods marked with `[Fact]`, and `[Theory]` with inline data covers parameterized cases. Each test runs on a fresh instance of its class, so shared state does not leak between tests by accident.

It was created by Brad Wilson and James Newkirk, and Microsoft uses it for much of .NET itself. Visual Studio, Rider, and the `dotnet test` CLI all support it well.

NUnit and MSTest remain widely used, and the right choice often follows what your team already uses. For a new ASP.NET Core project, xUnit with a mocking library like NSubstitute or Moq is a common combination.
