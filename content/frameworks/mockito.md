---
name: Mockito
slug: mockito
rank: 72
language: java
description: Popular mocking framework for Java and Kotlin unit tests, with a readable API for stubbing and verifying interactions.
logo: https://github.com/mockito.png?size=96
website: https://site.mockito.org
github: mockito/mockito
year: 2008
pricing: free
open_source: true
license: MIT
tool_type: testing
tags: [testing, mocking, java, kotlin, junit]
related_frameworks: [junit, testng]
features:
  - "when(...).thenReturn(...) stubbing"
  - "verify(...) checks calls and arguments"
  - "Argument captors and spies"
  - "Integrates with JUnit 5 through an extension"
install:
  maven: "org.mockito:mockito-core"
---

Mockito is how most Java developers replace a database client or HTTP service with a fake in a unit test. You create a mock, tell it what to return, run your code, and verify the right calls happened. The syntax reads close to English, which keeps tests understandable.

It integrates with JUnit 5 through an extension that creates mocks from annotations, and it works with Kotlin through helper libraries such as mockito-kotlin.

Heavy use of mocks can make tests brittle because they tie tests to implementation details. Prefer fakes or real in-memory components where practical, and use Mockito for true boundaries. It is a staple of enterprise Java test suites.
