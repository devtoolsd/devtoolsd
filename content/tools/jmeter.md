---
name: Apache JMeter
slug: jmeter
rank: 54
website: https://jmeter.apache.org
description: Veteran Java-based load testing tool with a GUI test builder, many protocol samplers, and reports, used for web, API, and database performance tests.
tool_type: testing
pricing: free
open_source: true
license: Apache-2.0
github: apache/jmeter
logo: https://github.com/apache.png?size=96
docs_url: https://jmeter.apache.org/usermanual
categories: [testing]
tags: [load-testing, performance, java, http, gui]
platforms: [windows, macos, linux]
languages: [java]
language: java
features:
  - GUI for building test plans, with a CLI for execution
  - Samplers for HTTP, JDBC, JMS, and more
  - Distributed testing across machines
  - HTML report generation
install: |
  brew install jmeter
---

JMeter has been the default load testing tool in enterprises since the early 2000s. You assemble a test plan from thread groups, samplers, and assertions in a GUI, then run it headless in CI to produce reports.

The XML test plans diff poorly, and the interface feels dated. Code-based tools like k6, Gatling, and Locust are friendlier to version control. JMeter's range of protocols still keeps it useful for older systems.
