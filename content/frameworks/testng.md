---
name: TestNG
slug: testng
rank: 40
language: java
description: Java test framework inspired by JUnit and NUnit, with annotations for grouping, parameterization, and parallel execution.
logo: https://github.com/testng-team.png?size=96
website: https://testng.org
github: testng-team/testng
year: 2004
pricing: free
open_source: true
license: Apache-2.0
tool_type: testing
tags: [testing, java, annotations, parallel, unit-tests]
related_frameworks: [junit, mockito]
features:
  - "Test groups, dependencies, and ordering"
  - "Data providers for parameterized tests"
  - "Parallel execution configured in XML or code"
  - "Reports and integrations with Maven and Gradle"
install:
  maven: "org.testng:testng"
---

TestNG came from Cedric Beust in 2004 as an answer to limits in the JUnit of that time. It added groups, dependencies between tests, data providers for parameterized runs, and parallel execution, which made it popular for large integration and Selenium suites.

JUnit 5 has since adopted many of those capabilities, so the gap has narrowed. TestNG still has a loyal following in enterprises that rely on its XML suite configuration and listeners.

For new Java projects, JUnit 5 is the more common choice and has wider tooling support. If you maintain an existing TestNG suite, there is no pressing need to migrate.
