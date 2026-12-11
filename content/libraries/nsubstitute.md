---
name: NSubstitute
slug: nsubstitute
rank: 44
language: csharp
description: Friendly .NET mocking library with a simple syntax for creating substitutes, setting return values, and checking calls.
logo: https://github.com/nsubstitute.png?size=96
website: https://nsubstitute.github.io
github: nsubstitute/NSubstitute
year: 2010
pricing: free
open_source: true
license: BSD-3-Clause
library_type: testing
tags: [mocking, testing, dotnet, csharp, substitutes]
frameworks: [xunit, nunit]
related_libraries: []
---

NSubstitute aims for readability: `var calc = Substitute.For<ICalculator>(); calc.Add(1, 2).Returns(3);`. It avoids the lambda-heavy setups of older libraries.

It became popular after Moq's 2023 controversy about collecting developer data in a library update. Mocking too much leads to brittle tests, so use it at boundaries.
