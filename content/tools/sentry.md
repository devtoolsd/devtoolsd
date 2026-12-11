---
name: Sentry
slug: sentry
rank: 84
website: https://sentry.io
description: Error tracking and performance monitoring that captures exceptions with stack traces, breadcrumbs, and release context.
tool_type: monitoring
pricing: freemium
open_source: false
license: FSL-1.1-Apache-2.0
github: getsentry/sentry
logo: https://github.com/getsentry.png?size=96
docs_url: https://docs.sentry.io
categories: [monitoring]

tags: [errors, crash-reporting, performance, tracing, session-replay]
platforms: [web]
company: Sentry
languages: [python]
language: python
features:
  - SDKs for nearly every language and framework
  - Grouped errors with stack traces and source maps
  - Performance tracing and session replay
  - Release health and suspect commits
  - Self-hosted option
install: |
  npx @sentry/wizard@latest -i nextjs
---

Sentry tells you when your app breaks and why. Add an SDK, and unhandled exceptions arrive grouped by cause with a stack trace, the user's breadcrumbs, the release, and often the commit that introduced them. Source maps turn minified JavaScript back into readable code.

It has grown into performance monitoring, distributed tracing, and session replay, and added AI-based debugging features. You can use the hosted service or self-host, which requires a fair number of containers.

Sentry uses the Functional Source License, which becomes Apache-2.0 after two years, so it is source-available rather than open source. For most teams, installing it early is one of the highest-value steps in a new project.
