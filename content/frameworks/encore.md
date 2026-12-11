---
name: Encore
slug: encore
rank: 40
language: typescript
description: Backend framework for Go and TypeScript that provisions infrastructure from your code, with built-in tracing, a local dashboard, and cloud deployment.
logo: https://github.com/encoredev.png?size=96
website: https://encore.dev
github: encoredev/encore
year: 2021
pricing: freemium
open_source: true
license: MPL-2.0
tool_type: web
tags: [backend, microservices, infrastructure-from-code, go, typescript]
related_frameworks: [nestjs, gin, hono]
features:
  - "Declare APIs, databases, and Pub/Sub in code"
  - "Local development dashboard with tracing"
  - "Generates infrastructure for AWS and GCP"
  - "Automatic API documentation and client generation"
install:
  brew: "brew install encoredev/tap/encore"
---

Encore reads your service definitions and understands what infrastructure they need: databases, queues, cron jobs. Locally it runs everything together with a dashboard showing requests and traces, and in the cloud it can deploy to your AWS or GCP account.

The idea of infrastructure from code reduces boilerplate and Terraform. It is opinionated about structure, so evaluate how well it matches your team's way of working before committing.
