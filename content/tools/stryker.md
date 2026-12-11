---
name: Stryker
slug: stryker
rank: 36
website: https://stryker-mutator.io
description: Mutation testing framework for JavaScript, TypeScript, C#, and Scala that checks whether your tests actually catch code changes.
tool_type: testing
pricing: free
open_source: true
license: Apache-2.0
github: stryker-mutator/stryker-js
logo: https://github.com/stryker-mutator.png?size=96
docs_url: https://stryker-mutator.io/docs
categories: [testing, code-quality]
tags: [mutation-testing, test-quality, javascript, dotnet, coverage]
platforms: [linux, macos, windows]
languages: [typescript]
language: typescript
features:
  - Introduces small changes called mutants into your code
  - Reports which mutants your tests failed to detect
  - Runners for Jest, Vitest, Mocha, and more
  - HTML reports with a mutation score
install: |
  npm init stryker
---

Code coverage tells you which lines ran, not whether the tests would notice a bug. Mutation testing changes your code in small ways, such as flipping a condition or removing a call, and checks if any test fails. Mutants that survive point to weak tests.

It is slow because it runs the test suite many times, so apply it to important modules or incrementally in CI. The score is a good guide to the real strength of your tests, especially for logic-heavy code.
