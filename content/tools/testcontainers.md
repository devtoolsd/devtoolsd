---
name: Testcontainers
slug: testcontainers
rank: 62
website: https://testcontainers.com
description: Libraries that start real databases, brokers, and other dependencies in throwaway Docker containers for integration tests.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: testcontainers/testcontainers-java
logo: https://github.com/testcontainers.png?size=96
company: Docker
docs_url: https://testcontainers.com/guides
categories: [testing, containers]
tags: [integration-testing, docker, databases, java, go]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Programmatic control of containers within tests
  - Modules for PostgreSQL, Kafka, Redis, and many more
  - Available for Java, Go, Python, Node.js, .NET, and Rust
  - Automatic cleanup after tests
install: |
  # add the dependency for your language, for example
  pip install testcontainers
---

Mocking a database in tests can hide bugs. Testcontainers starts a real PostgreSQL or Kafka for the duration of your test run, with a random port and automatic cleanup, so integration tests exercise actual behavior. It needs only a Docker-compatible runtime.

Docker acquired AtomicJar, the company behind it, in 2023, and the libraries remain open source. Tests start slower than with in-memory fakes, so reuse containers across tests where you can.
