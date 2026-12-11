---
name: Plausible Analytics
slug: plausible
rank: 52
website: https://plausible.io
description: Lightweight, privacy-friendly web analytics with no cookies and a single-page dashboard, available hosted or self-hosted.
tool_type: platform
pricing: paid
open_source: true
license: AGPL-3.0
github: plausible/analytics
logo: https://github.com/plausible.png?size=96
docs_url: https://plausible.io/docs
categories: [analytics]

tags: [analytics, privacy, gdpr, cookieless, self-hosted]
platforms: [web]
languages: [elixir]
language: elixir
features:
  - Script under 1 KB and no cookies
  - Single dashboard with goals and UTM tracking
  - Complies with GDPR without consent banners in most cases
  - Self-hostable community edition
install: |
  # see the plausible/community-edition repository for Docker setup
---

Plausible is a small, honest alternative to Google Analytics. A tiny script records page views and a handful of events, with no cookies and no personal data, and the whole picture fits on one dashboard. Most sites using it can skip a cookie consent banner.

It is built in Elixir and open source under AGPL-3.0, so you can host it yourself or pay for the managed service run by the European company behind it.

It does not offer deep funnels or user-level tracking, which is a deliberate choice. If you want a clean view of traffic sources and top pages without surveillance, it is a great fit. For product analytics, PostHog serves a different need.
