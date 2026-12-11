---
name: Mockoon
slug: mockoon
rank: 34
website: https://mockoon.com
description: Desktop app and CLI for creating mock REST APIs in seconds, with routes, templated responses, and proxy mode.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: mockoon/mockoon
logo: https://github.com/mockoon.png?size=96
docs_url: https://mockoon.com/docs
categories: [testing, api-tools]
tags: [mocking, rest, desktop, cli, development]
platforms: [macos, windows, linux]
languages: [typescript]
language: typescript
features:
  - Graphical editor for routes and responses
  - Templating with fake data helpers
  - CLI to run mock environments in CI or Docker
  - Proxy mode to forward unmatched requests
install: |
  brew install --cask mockoon
---

Mockoon is the friendliest way to stand up a fake API when the real backend is not ready. You click to add routes, write a response body, and start the server on a local port.

Environments are saved as JSON, so teams can share them and run the same mocks in CI. It lacks WireMock's depth for complex scenarios and is better for front-end development and demos.
