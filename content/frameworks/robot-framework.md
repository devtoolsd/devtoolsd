---
name: Robot Framework
slug: robot-framework
rank: 50
language: python
description: Keyword-driven automation framework for acceptance testing and robotic process automation, with readable test syntax and a large library ecosystem.
logo: https://github.com/robotframework.png?size=96
website: https://robotframework.org
github: robotframework/robotframework
year: 2008
pricing: free
open_source: true
license: Apache-2.0
tool_type: testing
tags: [testing, acceptance, bdd, rpa, automation]
related_frameworks: [selenium, playwright, pytest]
features:
  - "Tests written in tabular, keyword-based syntax"
  - "Libraries for Selenium, Playwright, REST, and SSH"
  - "Detailed HTML reports and logs"
  - "Extensible with Python or Java"
install:
  pip: "pip install robotframework"
---

Robot Framework lets non-programmers read and write tests using keywords such as `Open Browser` and `Click Button`. It is widely used in telecom, automotive, and enterprise QA, with libraries for web, API, and embedded testing.

Its text format is easy to review but can become verbose for complicated logic. Python teams often prefer pytest, and Robot's strengths are shared readability and rich reporting.
