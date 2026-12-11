---
name: WireMock
slug: wiremock
rank: 48
website: https://wiremock.io
description: Tool for mocking HTTP APIs with stubbed responses, request matching, and fault simulation, for use in tests and development.
tool_type: testing
pricing: freemium
open_source: true
license: Apache-2.0
github: wiremock/wiremock
logo: https://github.com/wiremock.png?size=96
docs_url: https://wiremock.org/docs
categories: [testing, api-tools]
tags: [mocking, http, api, java, stubs]
platforms: [linux, macos, windows]
languages: [java]
language: java
features:
  - Stubs with flexible request matching
  - Simulates delays, faults, and stateful scenarios
  - Runs embedded, standalone, or in Docker
  - Record and playback from real services
install: |
  docker run -p 8080:8080 wiremock/wiremock
---

When your service calls a payment provider or another team's API, tests need something to talk to. WireMock plays that role, answering with canned responses and letting you simulate timeouts and errors that are hard to trigger in real systems.

It started in Java but runs as a standalone server that any language can use. Mock servers can drift from real behavior, so back them with contract tests.
