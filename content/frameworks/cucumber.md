---
name: Cucumber
slug: cucumber
rank: 54
language: java
description: Behavior-driven development tool that runs plain-language Gherkin scenarios as automated tests, with implementations for many languages.
logo: https://github.com/cucumber.png?size=96
website: https://cucumber.io
github: cucumber/cucumber-jvm
year: 2008
pricing: freemium
open_source: true
license: MIT
tool_type: testing
tags: [bdd, gherkin, acceptance, testing, collaboration]
related_frameworks: [junit, selenium, playwright]
features:
  - "Scenarios written in Given, When, Then form"
  - "Step definitions in Java, JavaScript, Ruby, and more"
  - "Living documentation from tests"
  - "Integrates with Selenium and Playwright"
install:
  maven: "io.cucumber:cucumber-java"
---

Cucumber's goal is to let product people, testers, and developers agree on behavior in readable scenarios, then run those scenarios as tests. The glue code maps each sentence to a function.

It works best when the whole team reads and writes the scenarios. Used only by developers, it adds indirection compared with ordinary tests. Keep scenarios short and focused on business behavior, not UI clicks.
