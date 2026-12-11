---
name: Pact
slug: pact
rank: 44
website: https://pact.io
description: Contract testing framework where consumers record their expectations of an API and providers verify them, catching breaking changes between services.
tool_type: testing
pricing: free
open_source: true
license: MIT
github: pact-foundation/pact-js
logo: https://github.com/pact-foundation.png?size=96
docs_url: https://docs.pact.io
categories: [testing, api-tools]
tags: [contract-testing, microservices, api, consumer-driven]
platforms: [linux, macos, windows]
languages: [javascript]
language: javascript
features:
  - Consumer tests generate a contract file
  - Providers replay the contract against the real service
  - Pact Broker shares contracts and tracks compatibility
  - Libraries for many languages
install: |
  npm install --save-dev @pact-foundation/pact
---

In a microservice system, end-to-end tests are slow and fragile. Pact's approach has the consumer of an API describe what it needs, such as fields and status codes, and the provider team runs those expectations in their own build. A change that would break a consumer fails before release.

It requires discipline and a shared broker to be effective. Teams that use it well can deploy services independently with confidence.
