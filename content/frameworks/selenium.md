---
name: Selenium
slug: selenium
rank: 72
language: java
description: Long-standing browser automation framework built on the W3C WebDriver standard, with bindings for many languages.
logo: https://github.com/SeleniumHQ.png?size=96
website: https://www.selenium.dev
github: SeleniumHQ/selenium
year: 2004
pricing: free
open_source: true
license: Apache-2.0
tool_type: testing
tags: [testing, browser-automation, webdriver, e2e, cross-browser]
related_frameworks: [playwright, cypress, puppeteer]
features:
  - "WebDriver protocol controlling real browsers"
  - "Bindings for Java, Python, C#, JavaScript, Ruby, and Kotlin"
  - "Selenium Grid for running tests in parallel across machines"
  - "Selenium Manager downloads browser drivers automatically"
install:
  pip: "pip install selenium"
---

Selenium has been automating browsers since 2004, and its WebDriver protocol became a W3C standard that every major browser implements. You write scripts in your language of choice that open pages, click, type, and check results, and Selenium Grid distributes them across many browsers and machines.

It is the incumbent in enterprise QA, where test suites with thousands of cases and Java or C# teams are common. Selenium Manager removed much of the old pain of matching driver versions.

Newer tools such as Playwright and Cypress offer faster, less flaky tests with built-in waiting and nicer debugging, so most greenfield projects choose them. Selenium is still the right call for broad language and browser coverage, and for keeping existing suites running.
