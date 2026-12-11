---
name: PostHog
slug: posthog
rank: 76
website: https://posthog.com
description: Open-source product analytics suite with event tracking, session replay, feature flags, experiments, and surveys.
tool_type: platform
pricing: freemium
open_source: true
license: MIT
github: PostHog/posthog
logo: https://github.com/PostHog.png?size=96
docs_url: https://posthog.com/docs
categories: [analytics, feature-flags]

tags: [analytics, session-replay, feature-flags, experiments, self-hosted]
platforms: [web]
company: PostHog
languages: [python, typescript]
language: python
features:
  - Event and funnel analytics
  - Session replay and heatmaps
  - Feature flags and A/B experiments
  - Surveys and a data warehouse
  - Cloud with a free tier, or self-hosted
install: |
  npm install posthog-js
---

PostHog collects what users do in your product and lets you analyze it without sending data to a separate tool for each need. Funnels and retention charts sit next to session replays, feature flags, experiments, and surveys, all using the same event data. That tight integration is its main pitch.

The cloud version has a generous free tier and bills by usage, while the open-source edition can be self-hosted for those with privacy requirements. SQL access to your events makes custom analysis easy.

Self-hosting at scale is a real operational job because it relies on ClickHouse and Kafka. Use consent and privacy settings carefully, since session replay can capture sensitive input. For startups that want one tool for product analytics and experiments, it is a strong option.
