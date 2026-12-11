---
name: NUnit
slug: nunit
rank: 46
language: csharp
description: Long-running unit testing framework for .NET languages, with attributes, constraints, and parameterized tests.
logo: https://github.com/nunit.png?size=96
website: https://nunit.org
github: nunit/nunit
year: 2002
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [dotnet, testing, unit-tests, csharp, assertions]
related_frameworks: [xunit, aspnet-core]
features:
  - "Attributes like [Test] and [TestCase]"
  - "Constraint-based assertions"
  - "Parallel execution and test fixtures"
  - "Visual Studio and Rider integration"
install:
  dotnet: "dotnet add package NUnit"
---

NUnit started as a port of JUnit and grew into one of the standard testing frameworks for .NET. Its constraint model, such as `Assert.That(x, Is.EqualTo(3))`, reads naturally.

xUnit is the default in newer templates, while NUnit remains common in older and enterprise codebases. The two are close enough that moving between them is manageable.
