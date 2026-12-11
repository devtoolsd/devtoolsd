---
name: Locust
slug: locust
rank: 52
website: https://locust.io
description: Python load testing framework where user behavior is defined in code and tests are distributed across many machines.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: locustio/locust
logo: https://github.com/locustio.png?size=96
docs_url: https://docs.locust.io
categories: [testing]

tags: [load-testing, python, performance, distributed]
platforms: [macos, linux, windows]
languages: [python]
language: python
features:
  - Users and tasks written as ordinary Python
  - Web UI shows live statistics
  - Distributed mode with worker processes
  - Easy integration with any Python library
install: |
  pip install locust
---

Locust describes users as Python classes with tasks that run in a loop, which makes realistic scenarios easy to express using normal code and libraries. You start it, open the web interface, choose how many users to simulate, and watch requests per second and response times change live.

For bigger loads you launch worker processes across several machines, coordinated by a master. Because the tests are Python, they are easy to review and extend.

Python's concurrency limits mean each worker generates less load than k6's Go engine, so you may need more machines. It is a great choice if your team lives in Python and wants test logic to feel like application code.
